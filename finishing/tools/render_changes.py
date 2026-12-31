#!/usr/bin/env python3
"""Render the book with its prose colored by when it last changed.

    render_changes.py 2026-11-01 2026-12-31             # PDF outside the repository
    render_changes.py 2026-11-01 2026-12-31 --publish   # and into finishing/reports/,
                                                        # with a line in README.md

The range, both days included, is cut into seven spans (fewer if it is shorter
than seven days), red to violet. Each span is a diff from the last commit
before it began to its own last commit, in local time, and the first span's
baseline is the last commit before the range. The book printed is the one that
stood at the range's last commit; uncommitted edits are not in it.

What takes a color, and which:
  - The diff is by word, since a paragraph is one line of LaTeX.
  - The latest change wins: prose changed in two spans has the later color.
  - Where a rewrite leaves ISLAND or fewer old words in a row between new ones,
    those words count as part of the rewrite.
  - A run of MOVED or more words that stood anywhere in the book before the
    span is moved prose, not new, and keeps the color it had.
What takes none: deletions, bibliography entries and their notes, cross-
references, mathematics, diagrams, the contents pages, and punctuation right
after a citation (biblatex looks ahead at it, so it can't be wrapped), and a
changed one-letter word that opens a paragraph with no other change after it. A
rewritten sentence's color can take in the first word of the sentence beside
it when both open with the same word.

The pages are the ordinary proof's. The color is painted at shipout, after the
page is set, so it can't move a line; lua-ul's \\highLight, which marks the
unchecked citations, does move lines, so those keep it in white. The script
sets the plain book from the same commit and compares the two page by page. If
any page but the title page differs, it says which, publishes nothing and exits 1.
"""
import argparse, collections, datetime as dt, difflib, io, os, re, shutil
import subprocess, sys, tarfile, tempfile

ISLAND = 4
MOVED = 8
SECTIONS = 'manuscript/sections'
COLORS = ['FF9C94', 'FFC078', 'FFF07A', 'A9E59A', '94D2FF', 'A3A6F5', 'E3A6F2']
README_HEAD = '## Changes over time'
REPO = subprocess.run(['git', 'rev-parse', '--show-toplevel'], check=True,
                      cwd=os.path.dirname(os.path.abspath(__file__)), capture_output=True, text=True).stdout.strip()


def git(*args, raw=False):
    out = subprocess.run(['git', *args], cwd=REPO, check=True, capture_output=True).stdout
    return out if raw else out.decode()


def commit_before(day):
    return git('rev-list', '-1', f'--before={day}T00:00:00', 'HEAD').strip()


def sections_at(sha):
    if not git('ls-tree', '--name-only', sha, SECTIONS).strip():
        return {}
    tar = tarfile.open(fileobj=io.BytesIO(git('archive', sha, SECTIONS, raw=True)))
    return {m.name: tar.extractfile(m).read().decode()
            for m in tar if m.name.endswith('.tex')}


# --- finding the prose in the LaTeX ----------------------------------------
# Commands whose arguments are prose, with the number of arguments to pass over
# first. Any other command's arguments are skipped, so that one this script
# hasn't met costs a color and not the build.
PROSE = dict.fromkeys(
    'emph textbf textit textsuperscript textsubscript note footnote runin item part '
    'chapter section subsection paragraph boxtitle standing caption partintro '
    'partepigraph'.split(), 0)
PROSE['multicolumn'] = 2
TO_LINE_END = {'def', 'newcommand', 'renewcommand', 'setlength', 'dimexpr',
               'addcontentsline'}
ENV_ARGS = {'longtable': 1, 'tabular': 1, 'tabularx': 2, 'minipage': 1, 'list': 2}
WORD = re.compile(r'[^\s{}\\%~$&#\[\]]+|[\[\]]')
COMMAND = re.compile(r'\\([a-zA-Z@]+)\*?')


def group_end(t, i):
    """The index after the {...} or [...] that opens at i."""
    close, depth, j = ']' if t[i] == '[' else '}', 0, i + 1
    while j < len(t):
        if t[j] == '\\':
            j += 2
            continue
        if depth == 0 and t[j] == close:
            return j + 1
        depth += (t[j] == '{') - (t[j] == '}')
        j += 1
    return len(t)


def skip_args(t, i, braced):
    """Pass over optional arguments, and up to `braced` {...} ones."""
    while i < len(t) and (t[i] == '[' or t[i] == '{' and braced):
        braced -= t[i] == '{'
        i = group_end(t, i)
    return i


def words(t):
    """(start, end) of every word that is typeset prose."""
    out, i = [], 0

    def after(s, k):
        k = t.find(s, k)
        return len(t) if k < 0 else k + len(s)
    while i < len(t):
        if t[i] == '%':
            i = after('\n', i)
        elif t[i] == '$':
            i = after('$', i + 1)
        elif t[i] == '\\':
            m = COMMAND.match(t, i)
            if not m:       # \\% and the like; an accent takes its letter with it
                accent = t[i + 1:i + 2] in tuple('=.\'"`^~')
                i = skip_args(t, i + 2, 0) if t[i + 1:i + 2] == '\\' else i + 2
                if accent and i < len(t):
                    i = group_end(t, i) if t[i] == '{' else i + 1
                continue
            name, i = m[1], m.end()
            if name in TO_LINE_END:
                i = after('\n', i)
            elif name == 'begin' and t[i:i + 1] == '{':
                j = group_end(t, i)
                env, i = t[i + 1:j - 1], j
                if env.startswith('tikz'):
                    i = after('\\end{' + env + '}', i)
                else:
                    i = skip_args(t, i, ENV_ARGS.get(env, 0))
            else:
                i = skip_args(t, i, PROSE.get(name, 99))
        else:
            m = WORD.match(t, i)
            if m:
                out.append(m.span())
            i = m.end() if m else i + 1
    return out


# --- which span each word last changed in ----------------------------------
def carry(old, new, span, colors):
    """One file's word colors after a span, given its colors before it."""
    pos = words(new)
    a, b = [old[i:j] for i, j in words(old)], [new[i:j] for i, j in pos]
    out = [span] * len(b)
    ops = difflib.SequenceMatcher(None, a, b, False).get_opcodes()
    for q, (op, i1, i2, j1, j2) in enumerate(ops):
        if op != 'equal':
            continue
        n = j2 - j1
        if 0 < q < len(ops) - 1 and n <= ISLAND:
            size = lambda o: max(o[2] - o[1], o[4] - o[3])
            before, after = ops[q - 1], ops[q + 1]
            if (before[4] > before[3] and after[4] > after[3]
                    and n <= size(before) and n <= size(after)
                    and '\n' not in new[pos[j1 - 1][0]:pos[j2][0]]):
                continue
        out[j1:j2] = colors[i1:i2]
    return out


def history(shas):
    """The last commit's sections, and for each a span number per word (0: unchanged)."""
    old = sections_at(shas[0])
    colors = {f: [0] * len(words(t)) for f, t in old.items()}
    for span in range(1, len(shas)):
        if shas[span] == shas[span - 1]:
            continue
        new = sections_at(shas[span])
        was = {}
        for line in git('diff', '-M40', '--name-status', shas[span - 1], shas[span],
                        '--', SECTIONS).splitlines():
            p = line.split('\t')
            if p[0][0] == 'R':
                was[p[2]] = p[1]
        now = {}
        for f, t in new.items():
            g = was.get(f, f)
            if g not in old:
                now[f] = [span] * len(words(t))
            elif old[g] == t:
                now[f] = list(colors[g])
            else:
                now[f] = carry(old[g], t, span, colors[g])
        stood = {}
        for g, t in old.items():
            w = [t[i:j] for i, j in words(t)]
            for i in range(len(w) - MOVED + 1):
                stood.setdefault(tuple(w[i:i + MOVED]), (g, i))
        for f, t in new.items():
            c, w = list(now[f]), [t[i:j] for i, j in words(t)]
            for i in range(len(w) - MOVED + 1):
                if c[i] == span and c[i + MOVED - 1] == span:
                    hit = stood.get(tuple(w[i:i + MOVED]))
                    if hit:
                        g, k = hit
                        now[f][i:i + MOVED] = colors[g][k:k + MOVED]
        old, colors = new, now
    return old, colors


def mark(t, colors):
    pos, out, last, i = words(t), [], 0, 0
    while i < len(pos):
        a, b = pos[i]
        if not colors[i] or (t[a - 1:a] == '}' and not re.search(r'\w', t[a:b])):
            i += 1
            continue
        j = i
        while (j + 1 < len(pos) and colors[j + 1] == colors[i]
               and re.fullmatch(r'[ \t]*\n?[ \t]*', t[pos[j][1]:pos[j + 1][0]])):
            j += 1
        # microtype moves the first letter of a note or an item into the margin, and
        # finds it by looking at the next token. So a run that opens an argument, a
        # line or an item leaves its first letter outside, and 10 is added to its
        # number to have the painter reach back for it.
        opens = re.search(r'(^|[{\n]|\\item(\[[^\]]*\])?)[ \t]*$', t[:a][-200:])
        k = a + 1 if opens else a
        out += [t[last:k], '\\afchg{%d}{' % (colors[i] + (10 if opens else 0)),
                t[k:pos[j][1]], '}']
        last, i = pos[j][1], j + 1
    return ''.join(out) + t[last:]


# --- typesetting -----------------------------------------------------------
PREAMBLE = r'''
\newattribute\afattr
\protected\def\afoff{\afattr=-"7FFFFFFF\relax}
\protected\def\afchg#1#2{\afattr=#1 #2\afoff}
\pdfstringdefDisableCommands{\def\afchg#1#2{#2}}
\AtBeginDocument{\output\expandafter{\expandafter\afoff\the\output}}
\directlua{
  local A=luatexbase.registernumber("afattr")
  local C={@RGB@}
  local H,V,G=node.id("hlist"),node.id("vlist"),node.id("glyph")
  local get=node.get_attribute
  local function walk(box)
    local n=box.head
    while n do
      if n.id==H or n.id==V then walk(n) end
      local v=box.id==H and n.id==G and get(n,A)
      if v and v>0 then
        local last,m=n,n.next
        while m and get(m,A)==v and m.id\string~=H and m.id\string~=V do
          if m.id==G then last=m end
          m=m.next
        end
        if v>10 then
          local p=n.prev
          while p and p.id\string~=G and p.id\string~=H and p.id\string~=V do p=p.prev end
          if p and p.id==G and (get(p,A) or 0)<1 then n=p end
        end
        local w=last.next and node.rangedimensions(box,n,last.next) or node.rangedimensions(box,n)
        if w>0 then
          local l=node.new("whatsit","pdf_literal")
          l.mode=0
          l.data="q "..C[v\csstring\%10].." rg 0 -2.6 "..string.format("\csstring\%.3f",w/65781.76).." 10.4 re f Q"
          box.head=node.insert_before(box.head,n,l)
        end
        n=last
      end
      n=n.next
    end
  end
  luatexbase.add_to_callback("pre_shipout_filter",function(b) walk(b) return true end,"paint changes")
}
\ifdefined\refunchecked
  \renewcommand{\refunchecked}[1]{\highLight[white]{#1}}
  \def\refhighlightnote{In this copy, color marks when the prose last
    changed, by the dates at the top of each page. Citations no human has yet
    checked are not marked.}
\fi
\newcommand{\afkey}[2]{\colorbox{af#1}{\strut #2}\hspace{3pt}}
\AddToHook{shipout/foreground}{\put(0pt,-30pt){\makebox[\paperwidth]{%
  \fontsize{7}{8}\selectfont\fboxsep=1.5pt Changed:\hspace{4pt}@KEYS@}}}
'''


def label(first, last, years):
    y = f' {last.year}' if years else ''
    a, b = f'{first:%b} {first.day}', f'{last:%b} {last.day}'
    if first == last:
        return a + y
    return a + '–' + (str(last.day) if first.month == last.month else b) + y


def lualatex(tree, out):
    subprocess.run(['lualatex', '-interaction=nonstopmode', '-halt-on-error',
                    f'-output-directory={out}', 'book.tex'], cwd=f'{tree}/manuscript',
                   stdout=subprocess.DEVNULL, check=True)


def pages(pdf):
    """Each page's words with their positions in points, sorted; the legend at
    the top and the footer's time stamp left out."""
    page = re.compile(r'<page [^>]*>(.*?)</page>', re.S)
    word = re.compile(r'<word xMin="([\d.-]+)" yMin="([\d.-]+)"[^>]*>(.*?)</word>')
    html = subprocess.run(['pdftotext', '-bbox', pdf, '-'], check=True,
                          capture_output=True, text=True).stdout
    out = []
    for p in page.findall(html):
        w = [(s, float(y), float(x)) for x, y, s in word.findall(p)]
        stamp = {y for s, y, x in w if s == 'Rendered'}
        out.append(sorted(v for v in w if v[1] > 36 and v[1] not in stamp))
    return out


def same(a, b):
    """Are two pages the same words in the same places, to a twentieth of a point?"""
    return len(a) == len(b) and all(
        s == t and abs(y - v) < .05 and abs(x - u) < .05
        for (s, y, x), (t, v, u) in zip(a, b))


def build(sha, texts, colors, spans, work):
    plain, color = f'{work}/plain', f'{work}/color'
    for d in (plain, color):
        os.makedirs(d)
        names = [n for n in ('manuscript', 'finishing/refs.bib', 'cover_cropped.png')
                 if git('ls-tree', '--name-only', sha, n).strip()]
        tarfile.open(fileobj=io.BytesIO(git('archive', sha, *names, raw=True))
                     ).extractall(d, filter='data')
        os.makedirs(f'{d}/out')
    for f, t in texts.items():
        with open(f'{color}/{f}', 'w') as h:
            h.write(mark(t, colors[f]))
    years = spans[0][0].year != spans[-1][1].year
    rgb = ','.join('"%s"' % ' '.join('%.3f' % (int(c[i:i + 2], 16) / 255) for i in (0, 2, 4))
                   for c in COLORS)
    pre = ''.join('\n\\definecolor{af%d}{HTML}{%s}' % (i + 1, c) for i, c in enumerate(COLORS))
    pre += PREAMBLE.replace('@RGB@', rgb).replace('@KEYS@', ''.join(
        '\\afkey{%d}{%s}' % (i + 1, label(a, b, years)) for i, (a, b) in enumerate(spans)))
    master = f'{color}/manuscript/book.tex'
    src = open(master).read()
    if src.count('\\input{preamble}') != 1:
        sys.exit('book.tex at that commit does not input preamble.tex once; nothing built')
    with open(master, 'w') as h:
        h.write(src.replace('\\input{preamble}', '\\input{preamble}' + pre))

    out = f'{plain}/out'
    lualatex(plain, out)
    subprocess.run(['biber', '--input-directory', out, '--output-directory', out, 'book'],
                   cwd=f'{plain}/manuscript', stdout=subprocess.DEVNULL, check=True)
    lualatex(plain, out)
    # The last pass, plain and colored at once, from the same auxiliary files.
    shutil.copytree(out, f'{color}/out', dirs_exist_ok=True)
    jobs = [subprocess.Popen([sys.executable, __file__, '--pass', d]) for d in (plain, color)]
    if any([j.wait() for j in jobs]):
        sys.exit(f'the last pass failed; logs in {work}/*/out/book.log')
    a, b = pages(f'{out}/book.pdf'), pages(f'{color}/out/book.pdf')
    title = {i for i in range(min(len(a), len(b), 4)) if not same(a[i], b[i])
             and {'copy,', 'color', 'marks'} <= {s for s, y, x in b[i]}}
    bad = [i + 1 for i in range(min(len(a), len(b))) if not same(a[i], b[i]) and i not in title]
    print(f'pages: plain {len(a)}, colored {len(b)}; '
          f'title page {sorted(i + 1 for i in title)}; other pages that differ: {bad or "none"}')
    return f'{color}/out/book.pdf', len(a) == len(b) and not bad


def publish(pdf, since, until):
    stem = f'finishing/reports/manuscript-changes_{since}_to_{until}'
    n, rel = 1, stem + '.pdf'
    while os.path.exists(f'{REPO}/{rel}'):      # append-only: never replace one
        n += 1
        rel = f'{stem}_{n}.pdf'
    path = f'{REPO}/README.md'
    lines = open(path).read().split('\n')
    if lines.count(README_HEAD) != 1:
        sys.exit(f'README.md has no single "{README_HEAD}" heading; nothing published')
    at = i = lines.index(README_HEAD)
    while i + 1 < len(lines) and not re.match(r'#|---', lines[i + 1]):
        i += 1
        if lines[i].strip():
            at = i
    day = lambda d, y: f'{d.day} {d:%B}' + (f' {d.year}' if y else '')
    text = f'{day(since, since.year != until.year)} to {day(until, True)}' + (
        f', render {n}' if n > 1 else '')
    new = [f'- [{text}]({rel})']
    if not lines[at].startswith('- '):
        new.insert(0, '')
    shutil.copy(pdf, f'{REPO}/{rel}')
    lines[at + 1:at + 1] = new
    with open(path, 'w') as h:
        h.write('\n'.join(lines))
    print(f'wrote {rel}\nadded to README.md: {new[-1]}')


def main():
    os.environ['PATH'] = os.environ.get(
        'TEXLIVE_BIN', os.path.expanduser('~/texlive/2026/bin/x86_64-linux')
    ) + os.pathsep + os.environ['PATH']
    if sys.argv[1:2] == ['--pass']:
        return lualatex(sys.argv[2], f'{sys.argv[2]}/out')
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('since', type=dt.date.fromisoformat, help='first day, YYYY-MM-DD')
    ap.add_argument('until', type=dt.date.fromisoformat, nargs='?', default=dt.date.today(),
                    help='last day, YYYY-MM-DD (default today)')
    ap.add_argument('--publish', action='store_true',
                    help='copy the PDF to finishing/reports/ and add a line to README.md')
    ap.add_argument('--check-only', action='store_true', help='print the spans; build nothing')
    a = ap.parse_args()
    if not a.since <= a.until <= dt.date.today():
        sys.exit('the dates must run forward and end no later than today')
    days = (a.until - a.since).days + 1
    n = min(days, len(COLORS))
    edge = [a.since + dt.timedelta(days=round(days * i / n)) for i in range(n + 1)]
    spans = [(edge[i], edge[i + 1] - dt.timedelta(days=1)) for i in range(n)]
    shas = [commit_before(d) for d in edge]
    if not shas[0] or not sections_at(shas[0]):
        first = git('log', '--reverse', '--format=%cd', '--date=short', '--',
                    f'{SECTIONS}/*.tex').split()[0]
        sys.exit(f'no LaTeX sections before {a.since} to compare with; '
                 f'the first were committed on {first}')
    if a.until == dt.date.today() and git('status', '--porcelain', '--', 'manuscript').strip():
        print('NOTE: uncommitted changes under manuscript/ are not in this render')
    texts, colors = history(shas)
    count = collections.Counter(c for f in colors.values() for c in f)
    print(f'from {shas[0][:8]} to {shas[-1][:8]}')
    for i, (x, y) in enumerate(spans):
        print(f'  {x} to {y}  {count[i + 1]:>7,} words still in the book'
              + ('  (no commits)' if shas[i] == shas[i + 1] else ''))
    if a.check_only:
        return
    work = tempfile.mkdtemp(prefix='es-changes-')
    pdf, ok = build(shas[-1], texts, colors, spans, work)
    if not ok:
        sys.exit(f'the pages are not the proof\'s, so nothing is published; see {pdf}')
    if a.publish:
        publish(pdf, a.since, a.until)
    else:
        print(f'wrote {pdf}')


if __name__ == '__main__':
    main()
