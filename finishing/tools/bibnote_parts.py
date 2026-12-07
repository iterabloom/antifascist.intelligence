#!/usr/bin/env python3
r"""Bibliography notes in parts, one for each chapter that cites the source (D-1463).

A source cited in several chapters is cited for something different in each, and
its `note` said all of it at the first citation in every one of them. A note may
now be written in parts:

    note = {Read in the journal's open-access file.
            \notefor{21,F}{Cited for the proposal of a moratorium ...}
            \notefor{21,30}{Cited for the four necessary conditions ...}},

Text outside any \notefor prints at every citation. A part prints where the
citation stands in one of the chapters its keys name. A key is the chapter
file's `num` in manuscript/sections/ORDER.tsv, the key the distillation uses
for the same unit; gen_book.py writes `\bookunit{KEY}` into sections.tex before
each chapter and the preamble's `\notefor` reads it. A note with no parts
prints whole, as every note did before.

  bibnote_parts.py --check          the tags against the citations (in check_all.sh)
  bibnote_parts.py --show KEY       what prints for KEY in each chapter citing it
  bibnote_parts.py --stats          words printed now, against whole notes
  bibnote_parts.py --repeats        entries with a note cited in more than one chapter
  bibnote_parts.py --apply FILE     splice split notes into refs.bib

--check fails on a part whose key list is malformed or names no chapter, on a
\notefor inside a \notefor, and on a chapter that cites an entry and would print
nothing of its note (no untagged text and no part for it), since the citation
would then end on an empty unit. It lists, and does not fail on, a part tagged
for a chapter that no longer cites the entry: a chapter changes first.

--apply reads blocks of the form

    === KEY
    the whole new value of the note field

and refuses a block whose words, with the \notefor wrappers taken off, are not
the words of the note it replaces, in the same order. A split moves text into
parts and changes none of it. --allow-edits lifts the refusal for a block that
is meant to reword.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common  # noqa: E402
import distillation  # noqa: E402

REPO = common.REPO
BIB = os.path.join(REPO, "finishing", "refs.bib")
KEYLIST = re.compile(r"^[A-Za-z0-9.]+(,[A-Za-z0-9.]+)*$")


def _close(text, i):
    """Index of the brace closing the one at text[i]."""
    depth = 0
    j = i
    while j < len(text):
        c = text[j]
        if c == "\\":
            j += 2
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return j
        j += 1
    raise ValueError("unbalanced braces")


def notes(bib):
    """{key: (start, end)} of each entry's note value, braces excluded."""
    out = {}
    for m in re.finditer(r"^@\w+\{([^,\s]+),", bib, re.M):
        key = m.group(1)
        nxt = re.search(r"^@\w+\{", bib[m.end():], re.M)
        stop = m.end() + nxt.start() if nxt else len(bib)
        f = re.search(r"^\s*note\s*=\s*\{", bib[m.end():stop], re.M)
        if not f:
            continue
        i = m.end() + f.end() - 1
        out[key] = (i + 1, _close(bib, i))
    return out


def parts(note):
    """([(keys, text)], untagged text, errors) for one note value."""
    out, rest, errs, i = [], [], [], 0
    while True:
        j = note.find("\\notefor", i)
        if j < 0:
            rest.append(note[i:])
            break
        rest.append(note[i:j])
        a = note.find("{", j)
        try:
            b = _close(note, a)
            c = note.index("{", b)
            if note[b + 1:c].strip():
                raise ValueError("text between a part's keys and its body")
            d = _close(note, c)
        except ValueError as e:
            errs.append("malformed \\notefor: %s" % e)
            break
        keys, text = note[a + 1:b], note[c + 1:d]
        if not KEYLIST.match(keys):
            errs.append("bad key list {%s}" % keys)
        if "\\notefor" in text:
            errs.append("a \\notefor inside a \\notefor")
        out.append((keys.split(","), text))
        i = d + 1
    return out, " ".join("".join(rest).split()), errs


def citing_units():
    """{citation key: [unit keys in reading order]}."""
    us = distillation.units()
    out = {}
    for u in us:
        for path in u["files"]:
            text = open(os.path.join(REPO, path), encoding="utf-8").read()
            for m in re.finditer(r"\\autocites?((?:\[[^\]]*\])*(?:\{[^{}]*\}(?:\[[^\]]*\])*)+)", text):
                for group in re.findall(r"\{([^{}]*)\}", m.group(1)):
                    for k in group.split(","):
                        k = k.strip()
                        if k and u["key"] not in out.setdefault(k, []):
                            out[k].append(u["key"])
    return out, [u["key"] for u in us]


def printed(note, unit):
    """The text a citation in `unit` prints of `note`."""
    ps, rest, _ = parts(note)
    return " ".join([rest] + [t.strip() for ks, t in ps if unit in ks]).strip()


def bare(note):
    """A note's words with the \\notefor wrappers taken off."""
    ps, rest, _ = parts(note)
    out, i = [], 0
    while True:
        j = note.find("\\notefor", i)
        if j < 0:
            out.append(note[i:])
            break
        out.append(note[i:j])
        a = note.find("{", j)
        b = _close(note, a)
        c = note.index("{", b)
        d = _close(note, c)
        out.append(" " + note[c + 1:d] + " ")
        i = d + 1
    return "".join(out).split()


def check():
    bib = open(BIB, encoding="utf-8").read()
    ns = notes(bib)
    cites, units = citing_units()
    bad, stale, split = [], [], 0
    for key, (a, b) in sorted(ns.items()):
        ps, rest, errs = parts(bib[a:b])
        if not ps and not errs:
            continue
        split += 1
        for e in errs:
            bad.append("%s: %s" % (key, e))
        tagged = set()
        for ks, _ in ps:
            for k in ks:
                if k not in units:
                    bad.append("%s: part tagged for {%s}, which is no chapter's key" % (key, k))
                tagged.add(k)
        for u in cites.get(key, []):
            if not rest and u not in tagged:
                bad.append("%s: cited in chapter key %s, where no part of its note prints" % (key, u))
        for k in sorted(tagged):
            if k in units and k not in cites.get(key, []):
                stale.append("%s: part tagged for %s, which no longer cites it" % (key, k))
    for line in stale:
        print("bibnote_parts: listed, " + line)
    for line in bad:
        print("bibnote_parts: FAIL " + line)
    print("bibnote_parts: %d notes written in parts, %d tags gone stale, %d errors"
          % (split, len(stale), len(bad)))
    return 1 if bad else 0


def stats(show_repeats=False):
    bib = open(BIB, encoding="utf-8").read()
    ns = notes(bib)
    cites, _ = citing_units()
    whole = now = 0
    rows = []
    for key, us in cites.items():
        if key not in ns:
            continue
        note = bib[ns[key][0]:ns[key][1]]
        w = len(bare(note))
        p = sum(len(printed(note, u).split()) for u in us)
        whole += w * len(us)
        now += p
        if len(us) > 1:
            rows.append((w * len(us) - p, w, len(us), key, bool(parts(note)[0])))
    if show_repeats:
        for saved, w, n, key, done in sorted(rows, key=lambda r: -(r[1] * (r[2] - 1))):
            print("%s\t%d words\t%d chapters\t%s" % (key, w, n, "split" if done else "whole"))
        return 0
    print("bibnote_parts: note words printed, counting each citing chapter once: "
          "%d as whole notes, %d as written" % (whole, now))
    return 0


def show(key):
    bib = open(BIB, encoding="utf-8").read()
    ns = notes(bib)
    cites, _ = citing_units()
    if key not in ns:
        sys.exit("bibnote_parts.py: %s has no note" % key)
    note = bib[ns[key][0]:ns[key][1]]
    for u in cites.get(key, []):
        text = printed(note, u)
        print("--- chapter key %s (%d words)\n%s\n" % (u, len(text.split()), text))
    return 0


def apply(path, allow_edits):
    bib = open(BIB, encoding="utf-8").read()
    blocks = re.split(r"^=== *(\S+) *\n", open(path, encoding="utf-8").read(), flags=re.M)
    todo = {}
    for i in range(1, len(blocks), 2):
        todo[blocks[i]] = " ".join(blocks[i + 1].split())
    refused = []
    for key, new in todo.items():
        ns = notes(bib)
        if key not in ns:
            refused.append("%s: no note field in refs.bib" % key)
            continue
        a, b = ns[key]
        try:
            _, _, errs = parts(new)
            same = bare(new) == bare(bib[a:b])
        except ValueError as e:
            refused.append("%s: %s" % (key, e))
            continue
        if errs:
            refused.append("%s: %s" % (key, "; ".join(errs)))
        elif not same and not allow_edits:
            refused.append("%s: the words differ from the note it replaces" % key)
        else:
            bib = bib[:a] + new + bib[b:]
    with open(BIB, "w", encoding="utf-8") as f:
        f.write(bib)
    for line in refused:
        print("bibnote_parts: refused " + line)
    print("bibnote_parts: %d notes spliced, %d refused" % (len(todo) - len(refused), len(refused)))
    return 1 if refused else 0


def main():
    args = sys.argv[1:]
    if "--check" in args:
        return check()
    if "--stats" in args:
        return stats()
    if "--repeats" in args:
        return stats(show_repeats=True)
    if "--show" in args:
        return show(args[args.index("--show") + 1])
    if "--apply" in args:
        return apply(args[args.index("--apply") + 1], "--allow-edits" in args)
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main())
