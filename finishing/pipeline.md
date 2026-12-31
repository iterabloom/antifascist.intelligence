# Build pipeline

The book is LaTeX and builds two ways from the same `manuscript/book.tex`.
Verified end to end on this machine, most recently 2026-08-31 after P79 and P80,
against the committed proof pair rather than a build directory: **182-page PDF, lualatex +
biber, no undefined references and no undefined citations; and a one-file HTML page,
make4ht + biber, with 332 citation links made relative, one empty anchor dropped and
two duplicate ids dropped.** **The internal-link count is re-taken here and is 896
over 1,496 ids, with none broken and none duplicated.** The counts fall a little at every
rebuild because the compression passes keep cutting cross-references and citations along
with the prose carrying them; read a fall as the passes' work unless the broken or
duplicated columns move off zero, which is the number that would signal a defect.
**This rebuild is the cleanest instance of that reading yet**: links fell 932 to 896,
exactly the 36 cross-references P79 and P80 removed between them, and the id count did
not move at all, because neither pass cut a section or a heading. P77's 84-link fall was
the same arithmetic against the glossary. P78 moved the link count not at all and the id
count up three, which is what a pass that converts a construction rather than cutting a
claim looks like in these columns. The P53 figure, 1,091 over 1,589, was dropped as
uncarryable at P57 and is not comparable.

**Count the links with a parser that accepts single quotes.** tex4ht writes `id='x1-1000'`
and `href='#introduction'`, not double-quoted attributes, and a regular expression written
for `id="..."` returns zero over zero on a 944K page. That is a measurement failure and it
looks exactly like a clean result; it was reported as one for a moment during the P80
proofs before the raw `id=` count contradicted it.

## What is available here

TeX Live 2026 installed under `$HOME/texlive/2026` — user-space, because there
is no root on this machine and `apt` was therefore not an option. `lualatex`,
`biber` 2.22, `make4ht`/`tex4ht`, `scheme-medium` plus `collection-latexextra`.
Also `libreoffice` 24.2.7 headless, `gs`, `pdfinfo`/`pdftotext`, python 3.12,
node 20. **Not** here: `pandoc`, ImageMagick's `convert`, `tidy`. Nor, found at P62,
either Python package `redundancy.py` needs: `sentence_transformers` for its default
backend and `sklearn` for its `--tfidf` fallback. **That tool cannot run on this
machine**, and a redundancy check has to be done another way — P62 used shared n-grams
between the new section and the sections it drew from.

`~/texlive/2026/bin/x86_64-linux` is **not** on the default PATH. `build_tex.sh`
adds it; set `TEXLIVE_BIN` to override.

## The commands

```sh
finishing/tools/build_tex.sh  [OUTDIR]     # the PDF        default $TMPDIR/es-build
finishing/tools/build_html.sh [OUTDIR]     # the HTML page  default $TMPDIR/es-build
finishing/tools/build_proof.sh [DATE]      # both, into finishing/reports/
```

`build_tex.sh` runs lualatex → biber → lualatex twice, from
`manuscript/book.tex`, with `-output-directory` so no aux files land in the
source tree. Two runs after biber: the first resolves citations, the second the
TOC and any page references that moved because of them. About 30 seconds.

`build_html.sh` runs the same sequence through `make4ht`, which drives lualatex
in tex4ht's dvi mode and converts the result. The sequence is in
`finishing/tools/html.mk4`, passed with `-e`, because make4ht's own default does
not run biber and biblatex would emit an empty bibliography. What make4ht leaves
behind is a page plus a stylesheet plus a dozen intermediates;
`finishing/tools/html_single_file.py` folds the stylesheet in, makes the citation
links relative so the file can be renamed, gives it the book's title, drops
tex4ht's one keyless anchor and any id it has already used, and refuses to write
anything it cannot verify. The de-duplication is D-095: tex4ht draws section and
citation anchors from one counter, so a chapter's title anchor and a citation
anchor can be the same id, and it can hang a heading's readable slug on a later
paragraph. It keeps the first, which is what the links point at, drops the rest,
and prints what it dropped. About 18 seconds.

**What each is for.** The PDF is the typeset book: it is the only one of the two
that can be page-proofed, because it is the only one with pages. The HTML is the
book to read in a browser and search with ctrl-F, and it is better than the PDF
at one thing — every `section~\ref` is a link you can follow and come back
from, and every `\autocite` jumps to its entry in the References. Nothing about
widows, breaks, or the shape of a page can be judged in it.

Build products go to the scratchpad, with one standing exception: the whole-book
proof is committed as `finishing/reports/whole-book-proof_<date>.pdf` **and
`.html`**, so the repository carries a readable copy of the book and not only its
sources. `build_proof.sh` writes both, so the two cannot drift apart — an HTML
proof a week older than the PDF beside it would be worse than none, because
nothing about it would say so. Rebuild and recommit whenever the manuscript
changes materially, and delete the older pair in the same commit; the script
prints the `git rm` lines for it.

`.gitattributes` marks both `-diff -merge`. They are generated whole on every
rebuild, and a megabyte of regenerated markup diffed line by line would bury the
source changes in the same commit — the cost D-068 named below, which the PDF
carries by being binary and which the HTML would otherwise carry worse.

That exception has been withdrawn and restored once each. It was withdrawn on
2026-08-25 (D-068), and both PDFs deleted, because a binary rewritten in most
manuscript commits inflates every diff-based review of the branch; it was
restored the same day (D-072) on the author's instruction. **The cost D-068
named has not gone away** — if a review tool refuses the branch on size again,
that is this file, and the fix is to pass a base after the proof's last change
rather than to delete it a second time without a ruling.

The one-off `ch2-3-proof_2026-08-23.pdf` was deleted by D-068 and is not
restored: it was stale from the day it was committed.

To eyeball a page without a viewer:

```sh
gs -dNOPAUSE -dBATCH -sDEVICE=png16m -r95 -dFirstPage=6 -dLastPage=6 \
   -sOutputFile=page.png book.pdf
```

## The draft apparatus

Every page of the PDF carries a DRAFT watermark behind the text and a footer
reading `PREPRINT · WORKING MANUSCRIPT · Rendered MM/DD/YYYY HH:MM · N/226
bibliographic entries human-checked` (D-319). **One switch turns all of it
off**: `\draftmodefalse` in `manuscript/preamble.tex`, which silences the PDF's
footer and watermark and the HTML's bar and tiled background together. **Built
both ways the book is 153 pages**, so the apparatus costs no pagination and page
counts stay comparable across it; re-measured at D-335, both ways, it is 164.

**The title page's verification sentence is not part of the apparatus** (D-922).
In every build, under the legal notice, it says how many of the bibliography's
entries a human has checked against the source each names, from the same two
generated counts, and where the ledger is. The switch leaves it standing; in
draft mode the grey stamp under it carries only the PREPRINT words and the
timestamp, so the count is on the title page once. `--tex` keeps the sentence
with the numbers written in.

**The two rendered single files carry no trace of it, and the switch is not how**
(D-335). `render_markdown.py` dropped the status line from the Markdown, and its
`--tex` form removes the apparatus from the preamble it inlines — the
conditional blocks whole, the definitions whose bodies name it, the generated
counts, and the comment paragraphs explaining all three — so the file reads as
though the apparatus had never been written. Turning it off was tried first and
was not enough: `\draftmodefalse` leaves the machinery and its commentary on the
page for a reader to wonder about, and the point of those files is that they are
handed to a reader. **The strip is a set of rules about shape and the gate after
it is what makes that safe**: the script writes nothing if a word of the
apparatus vocabulary survives in the master or the preamble, naming what it
found, so growing the apparatus fails the render loudly instead of leaking into
it. The book's own prose is held aside behind a sentinel while that runs, since
*watermark* is an ordinary word in a book that cites a paper about watermarking.
**The cost is that a PDF built from the rendered `.tex` is a draft with nothing
on it saying so**; the proof is built from `manuscript/book.tex`, where the
apparatus is untouched.

**The count comes from `finishing/refs-ledger.tsv` and cannot drift from it.**
`refs_ledger.py` generates `manuscript/draft-status.tex`, the two macros the
preamble prints, and its `--check` is in `check_all.sh`, so a stale macro file
fails the suite and the pre-commit hook before it can reach a page. **The
timestamp beside the count is not generated**: TeX computes it from `\time`,
`\month`, `\day` and `\year` as the job starts. That is deliberate — a
generated file that changed on every build would make its own `--check`
meaningless — and it is plain TeX arithmetic rather than `\directlua` so the
Overleaf round trip below still compiles on an engine that is not LuaTeX.

**Every citation of an entry no human has checked is highlighted orange**
(D-641). `draft-status.tex` also lists each checked entry as
`\refcheckedkey{KEY}`, and the preamble wraps biblatex's per-key `cite` macro so
that a key not on that list is set on an orange highlight, in the PDF by
`lua-ul`'s `\highLight` and in the HTML as a `ref-unchecked` span that
`html_single_file.py` colours. Under an engine other than LuaTeX the text itself
is set orange. In `\autocites{a}{b}` each key carries its own state, and the
brackets and locators stay plain. The title page says what the orange means,
in a sentence after the verification sentence with a sample of the mark
(`\refhighlightnote`, D-1302). The highlight and that sentence belong to the
apparatus: `\draftmodefalse` removes both, and the `--tex` render strips both. **To clear one,
a human marks the entry and rebuilds**:

```
finishing/tools/refs_ledger.py --mark KEY [KEY ...] --by INITIALS
finishing/tools/refs_ledger.py --unmark KEY [KEY ...]
finishing/tools/refs_ledger.py --toggle KEY [KEY ...] --by INITIALS
```

`--toggle` flips each key and prints where it landed. Editing the `checked`
column of `refs-ledger.tsv` by hand and then running the script with no
arguments does the same. Only a human check is entered there. Under D-772 an
agent's check is reported to the author and recorded in `DECISIONS.md`, not in
the entry, and leaves the entry highlighted.

**The watermark does not reach the PDF's text layer.** `pdftotext` finds
PREPRINT on all 153 pages and DRAFT on none, so the word cannot contaminate a
copy-paste, a `pdftotext` grep, or a word count taken from the PDF.

**The HTML gets an equivalent, not a copy**, because the page has none of the
pages the instruction was written for: `html_single_file.py` adds a tiled SVG
background and a bar fixed to the bottom of the window, both suppressed under
`@media print`. It lifts the status line out of the rendered page rather than
rebuilding it from the ledger, so the bar and the PDF's footer are one string
set once by TeX and cannot disagree.

## The Overleaf round trip

`finishing/tools/overleaf.py` takes the manuscript out to Overleaf for visual
editing and brings it back (D-169). Two subcommands, and **packages live outside
the repository** — `~/book-scratch/overleaf/` by default, beside
`choose-a-random-page.py`'s output. A path under the repository root is refused
in both directions, because a zip of the manuscript in the tree is a build
product and it would be committed.

```sh
finishing/tools/overleaf.py export                    # -> ~/book-scratch/overleaf/
finishing/tools/overleaf.py import ZIP --dry-run      # report, write nothing
finishing/tools/overleaf.py import ZIP                # apply, repair, check
```

**Always dry-run first.** It reports exactly what would be written, and it is
the only cheap way to see a conflict before it becomes a diff.

**The package** is `manuscript/` flattened to its own root — `book.tex`,
`preamble.tex`, `sections.tex`, the 137 section files — plus `refs.bib`, a
README and a manifest. **One line is rewritten**: `preamble.tex`'s
`\addbibresource{../finishing/refs.bib}` becomes `refs.bib`, because that is the
only path in the build escaping `manuscript/` and an Overleaf project has
nothing outside itself. Everything else travels byte for byte. The rewrite is
exact-match and counted in both directions; if the line is not there to reverse,
the file is reported and not applied rather than guessed at.

**Set the compiler to LuaLaTeX in Overleaf** — gear icon → Compiler. The book
loads `fontspec` and does not build under pdfLaTeX. Overleaf's documentation
gives that menu as the way to set it, so the package does not try from inside a
file. Verified: the exported package compiles on its own to **186 pages with no
undefined references**, the same as `build_tex.sh` on the same commit.

**The main document is `book.tex`, and until D-170 the package did not make that
findable.** Overleaf chooses a project's main file by scanning for
`\documentclass`, which lived in `preamble.tex` — so Overleaf compiled the
preamble, hit end of file with no `\begin{document}`, and aborted on
`(job aborted, no legal \end found)` under the banner `<*> preamble.tex`. **The
package was fine and the entry point was wrong**, which is what that error means
wherever it appears. D-170 moved `\documentclass` into `book.tex`, leaving it
the only file in the package that carries one. The move is output-neutral: the
PDF before and after is 186 pages with an identical `pdftotext` digest, and the
HTML build is unaffected.

**What that fixes and what it does not.** What is verified here is that
`book.tex` is now the sole bearer of `\documentclass` and that the local builds
do not move. **Whether Overleaf's detection then picks it is a fact about
Overleaf and is not verifiable from this machine** — and an existing project
remembers the main file it was given, so re-uploading into one that already
chose `preamble.tex` will keep that choice. The fallback is the file tree:
right-click `book.tex` → Set as Main File, or Menu → Main document.

**The claim above was published before it was fully true.** It read that the
package "compiles there as it stands," and the page and reference counts in it
are right and reproduce. The upload it describes must have had its main file set
by hand, and the step went unrecorded — the first real Overleaf compile after
D-169 failed on exactly this. **A round trip verified by its output is not
verified end to end**; the steps taken to reach that output are part of what
gets recorded, and one of them was missing.

**What the import is up against**, and the answer to each:

- **`sections.tex` is generated.** It has to be in the package or Overleaf
  cannot compile, so it goes out and is then ignored on the way back and
  regenerated from `ORDER.tsv`. The TOC is not in the package at all.
- **Four files carry each heading.** The `.tex` heading is authoritative
  (D-011); `ORDER.tsv`, `outline.tsv` and `ledger.tsv` each keep a copy of the
  title, and a mismatch with `ORDER.tsv` fails `check_structure.py` **fatally**.
  A retitle in Overleaf is fine: the import syncs all three and prints every
  line it changed. `--no-sync-titles` leaves them stale, which fails the suite.
- **The repository moves while the author edits.** The manifest records both
  what was exported and what the repository held at the time, so the import
  tells "Overleaf changed this" from "the repository changed this" and
  **refuses the file where both moved**. All three cases were tested and
  separate correctly. Delete the manifest and that distinction is gone; the
  import then refuses to run without `--no-manifest-ok`.

**Structural change stops the import with nothing written.** A renumber, a
heading-depth change, a heading that no longer opens the file, and a deleted or
renamed section were caught together in one run and none of them was applied.
Each needs rows in `ORDER.tsv`, `outline.tsv` and `ledger.tsv`, or a
renumber-map and a sweep of every `\ref` — none of which are in the package.
Those are made in the repository, not in Overleaf. A file Overleaf added is
reported and never applied, for the same reason.

After applying, the import runs `refresh_order_shas.py`, `gen_book.py`,
`headings.py --write-toc` and `check_all.sh`, and prints the result. **A green
suite means the structure survived the trip, not that the prose did** — what
came back is writing, and writing is read. `git diff` is the read, which is why
the import refuses a dirty tree without `--allow-dirty`.

One oddity the round trip surfaced and did not change:
`manuscript/sections/ch12/12_02_03.tex` is the only file in the manuscript with
no final newline. Normalizing it on the way back invented an edit to a file
nobody had opened, so the import now restores a final newline only where the
repository's own copy has one.

## "Make the proofs"

**Translated editions** (D-808, D-810). Plain "proofs please" is the English
alone. The author names editions to include them: "proofs please plus
Ukrainian, Farsi, French" is `build_proof.sh --langs uk,fa,fr`, and "proofs
please all languages" is `--all-languages`. For each named edition, before the
first commit:

- `finishing/tools/editions.py --lang CODE --stale` lists the sections whose
  English has changed since they were translated; `--diff PATH` shows each
  change word by word.
- Bring each stale translation up to date: change the sentences the English
  changed, nothing else, using the edition's glossary. Then
  `editions.py --lang CODE --record PATH --status draft --by agent`. A section
  a reviewer had passed goes back to `draft`, because the changed sentences are
  unreviewed.
- The DECISIONS row says which sections of which edition changed.
- A section that can't be brought up to date in the run (a rewrite too large,
  a term not yet settled) is left stale and reported. The edition prints it in
  English, and its title page names it, so no edition prints a translation of
  English that no longer exists.

An English-only run touches no edition, and each edition's proof keeps its own
date until a run names it. Two related phrases: **"settle chapter N"** (in an
edition, or in all of them) means translate that chapter as a draft, add the
terms it needs to the glossary as `proposed`, and record it; the next run that
names the edition publishes it. **"Approve the glossary"** (all of it, or named
terms) sets those terms to `approved`.

An author's phrase — "make the proofs," "do the proofs," or any near variant —
that names a fixed sequence, not just a build. It means all of this, in order:

1. **Commit whatever is in the tree, to `main`, and push.** Directly to `main`;
   this gesture does not open a branch. Say what is being committed before
   committing it if it is more than the work just discussed — "everything" is
   the instruction, and a surprise in the diff is the author's to catch, not
   mine to swallow.
   **Then bring the distillation up to date** (D-1250), before the build:
   `finishing/tools/distillation.py --stale` lists the chapters whose text has
   changed since their entry in `finishing/distillation.md` was last checked,
   and "The distillation" below says what is done for each. It comes after the
   first commit because an entry is recorded against the commit that holds the
   text it was checked against. Its changes go into the second commit.
   **And re-read the dated legal statements** (D-111, Q-042; written in here at
   D-1437). Four passages state the law or a treaty's status as of a date, and
   each can be overtaken between one proof and the next: the removal cases in
   `ch18/18_01.tex` and `chC/C.tex` (*Slaughter*, *Cook*, and the bibliography
   note on *Cook*, which says where that dispute stands); the CFPB's funding in
   `chC/C.tex`; the Council of Europe Framework Convention's ratifications
   in `ch16/16_07.tex`; and, since D-1461, the record of the Iran campaign's
   authorization "as of 24 September 2026" in the box of `ch07/07_05.tex` and
   in `chB/B_06.tex`, which later votes or hostilities overtake. An agent with the network reads each against the
   court's, the depositary's or the agency's own page and reports what has
   changed since the date the text gives; a change to the text is a decision
   row like any other. Last done on 2026-12-03 (D-1437). A run that skips the
   re-read says so in its row.
2. **Run `finishing/tools/build_proof.sh`.** Both formats, one date. The
   English alone, unless the author names editions (below).
3. **Remove the previous dated pair** if the date has rolled over. The script
   prints the `git rm` lines; the proof is one pair replaced, not a series.
   **Rolled over in local time**, which is what `build_proof.sh` names files by
   (`date +%F`) and what this repository's `name_YYYY-MM-DD` convention has
   always meant. The machine runs on US Eastern, so between roughly 20:00 and
   midnight local the UTC date is already tomorrow and the proof's is not.
   Checking `date -u` and concluding the pair needs renaming is a mistake this
   file now records because it was made. Read `date`, not `date -u`.
4. **Point the README's links at the new files.** Both of them, in the "Read the
   book" line under the subtitle, and, in the "Translated editions" line after
   it, the link and date of each edition built this run (D-811). A link to a proof that is no longer there is
   worse than no link.
5. **Commit the proofs, the README and the distillation, and push again.** Two
   commits, not one: the work is legible in the first, and the second is
   generated output.
6. **Rotate `STATE.md`'s lead and bring its open list up to date** (D-1253;
   "STATE.md's lead", below, has the form and the steps). The new status
   paragraph goes in with `finishing/tools/state_lead.py --rotate FILE`, which
   retires the old one; the open list under it is edited in place, items this
   run closed taken out and items it opened put in. `state_lead.py --check`
   runs in `check_all.sh` and fails on a second live lead, on a lead that
   points at another lead for its open items, and on a lead grown past its
   limits, so the second commit can't be made with the lead in the state
   D-1030 and D-1253 each had to clear.
   **And re-read the top of `STATE.md` for what the build just falsified.** A lead
   written before the proofs says the proofs are behind, and how many pages the
   old ones had. Both are false the moment step 2 finishes, and nothing in the
   suite checks prose. This happened three times on 2026-09-18 alone — the
   tool names at `9a26e58`, *Groups B and C have not arrived* at D-396, and the
   proof status at D-399 — so it is a step and not a reminder. The page count,
   the word count and the commit the pair was built from all live in that lead.

**A pass that runs on a branch leaves "proofs please" meaning main.** The notes
pass (D-906 to D-914) ran on `p222-notes` in a second worktree, merged to main
at D-914 and removed; while it was open, a proof of the branch was built into
scratch with the underlying script, `finishing/tools/build_tex.sh <scratch
dir>`, sent with `~/upload-tool/upload.sh` on the author's ask, and never
committed. The reason stands for the next branch: `build_proof.sh` run in a
worktree would overwrite the dated pair main's README points at.

   **And check for a sentence that was already false before the build**, which
   this step as first written does not reach. At D-404 the live lead carried
   *two* proof-status sentences four apart: D-402's correct one, and D-393's
   *the committed pair is current*, naming a pair deleted that morning at a page
   count two builds old. It had been false for ten passes and step 6 had run
   twice in between, both times looking only for what the build had just
   changed. **The rule is one live proof-status sentence in the lead. Where
   there are two naming different pairs or different page counts, the older is
   false** — but **the grep that answers it has to be anchored, and the
   sentence you are reading is why.** The live lead is everything above the
   first `**Superseded lead, kept for the record.**` *at the start of a line*:
   `grep -n '^\*\*Superseded lead'` gives it — line 83 of `STATE.md` at D-405,
   56,056 characters, 4.4 percent of the file. **Run the command rather than
   trusting a figure written into the lead**, which cannot survive the
   paragraph that reports it: every figure D-404 and D-405 recorded for this
   region was measured before that same pass's paragraphs went in. **Split on the bare string
   and the boundary lands in this paragraph instead**, which quotes the marker
   in order to define it — line 31, a region 60 percent too small that ends
   mid-lead, measured at D-405. **And the count includes quotations of the
   retired sentence, not only live assertions**: `grep -c 'pair is current'`
   reads 2 today with nothing wrong, one hit being the superseded sentence
   D-404 cut back and the other D-404's report of it, both past tense. **Read
   the hits, do not count them.**

Step 5 is why it is two commits. A megabyte of rebuilt proof in the same commit
as the prose that changed makes the prose unreadable in the diff, which is the
cost D-068 named and `.gitattributes` only partly pays down.

**A limit worth knowing before relying on the README's HTML link.** GitHub does
not render a committed `.html`; following that link gets the source or a
download, not a page. The PDF link renders in GitHub's own viewer and works.
Serving the HTML as a page needs a decision the repository has not taken —
GitHub Pages, or a third-party renderer — and it is recorded in D-083 rather
than chosen here.

## Change over time

An author's phrase — "please render change over time between X and Y dates" —
names this sequence (D-1646, D-1647; `agents_repository.md`, "Author's
Shorthand"). "Proofs please" does not
include it.

1. **Commit first** if the range ends today and the manuscript has uncommitted
   edits he wants in it. The tool renders commits and says so when it leaves
   edits out.
2. **Run `finishing/tools/render_changes.py X Y --publish`**, dates as
   YYYY-MM-DD, both days included. Two to three minutes. Without `--publish` the
   PDF stays outside the repository; `--check-only` prints the seven spans and
   their word counts and builds nothing.
3. **Look at a few colored pages**, one of them with a change whose date is
   known.
4. **Commit and push** the PDF and the README line, with a DECISIONS row.

The range is cut into seven spans, red to violet, and the latest change wins.
The script's docstring has the rules: what counts as a rewrite, what counts as
moved prose, and what takes no color, deletions among them.

**The page numbers are the proof's.** The script also sets the plain book from
the same commit and compares the two page by page. If any page but the title
page differs, it publishes nothing.

**The README's list is append-only.** A second render of the same range gets
its own file, ending `_2`, and its own line. The PDFs stay when the dated proof
pair is replaced. Each is about 5.5 MB, kept for good.

## STATE.md's lead

`finishing/STATE.md` opens with what a session reads first. Twice the lead
stopped being one thing: 145 leads stood live on 2026-10-25 (D-1030) and thirty
on 2026-11-23 (D-1253), each written on top of the last and ending "the open
items of the lead below stand". The cause both times was the same. The open
items lived inside the paragraph that reports a proof build, so every build
made a new paragraph and every new paragraph had to point at the old one or
copy its list. The form below separates the two, and a tool holds it.

**The live lead is everything above the first heading of `STATE.md`,** the
line `# Where the older state went` since D-1255. It has two parts and nothing else. **Former leads are
not kept in `STATE.md`.** They are in `finishing/STATE-superseded-leads.md`,
newest first (D-1254), and `--check` fails if one is left in `STATE.md`. The
passage under step 6 of "Make the proofs" that finds the lead's end by
`grep -n '^\*\*Superseded lead'` describes the file as it was before that
move; the heading is the boundary now.

1. **The status paragraph.** Line 1 of the file, one paragraph, beginning
   `Read this first. **Updated YYYY-MM-DD, after the proofs of D-NNNN.**` It
   says which commits hold the work, which pair was built and from what, the
   page count, the footer count, what the logs showed, which pages were looked
   at, and in a sentence or two apiece what the decisions it carries did. It is
   the only line in the file that begins "Read this first.", and it is at most
   700 words: what a decision changed, file by file, is the DECISIONS row's to
   say and not the lead's.
2. **The open list.** A line beginning `**Open items.**` that says when the
   list was last checked against the tree as a whole, and under it one bullet
   to an item, grouped under italic heads. Each bullet states its item in full,
   says who it waits on where that isn't plain, and names where it came from: a
   decision number, or a date. **No item is a pointer to another lead.** "The
   open items of the lead below stand" is the sentence this form exists to
   retire, and `--check` fails on it.

**At each proof run** (step 6 of "Make the proofs"):

1. Write the new status paragraph to a file outside the repository and run
   `finishing/tools/state_lead.py --rotate FILE`. The tool puts it on line 1
   and moves the old one to the head of `finishing/STATE-superseded-leads.md`,
   its opening words changed to `**Superseded lead, kept for the record.**`.
   Nothing else in the old paragraph changes, and nothing in that file is
   edited afterwards.
2. Edit the open list in place. **Take out** each item the run's decisions
   closed, and say in the DECISIONS row which items those were. **Put in** each
   item the run opened: what the row calls not done, not verified, left, or the
   author's to rule on. **Reword** an item the run changed. An item the run
   didn't touch stays as it is, with the decision number or date it already
   carries.
3. Run `state_lead.py --check`. It fails on a form error and prints the
   counts.

**An item leaves the list in one of two ways:** a decision closes it, or a
check against the tree finds it already closed, and the row that records the
check names it. Nothing leaves because it is old, and nothing leaves by being
left out of a rewrite.

**Agent-drafted text the author has not read is not an open item** (the
author's instruction, 2026-12-02, D-1392). The list does not track which
passages he has or hasn't read in place, on a page or in proof, and a run adds
no item for it. Whose wording a passage is stays in the DECISIONS row that
applied it.

**The whole list is rechecked against the tree** when `--check` prints its
notice, which it does thirty days after the date on the `**Open items.**` line
or when the list passes 150 items, and whenever the author asks. The recheck
is the method of D-1253: Opus subagents, as for the distillation. One or more
take the list in groups and test each item against the manuscript and the
record, by the phrase it quotes and not by a section number, since the book
has been renumbered more than once; each item comes back *open* with what
shows it, *closed* with the file and line or the decision that closed it, or
*not rechecked* with the reason. A fresh agent checks a sample of the *closed*
verdicts, since a wrong one drops an item for good. The session splices the
result in, changes the date on the `**Open items.**` line, and records in
DECISIONS which items were found closed.

**What the tool does not do.** It checks the lead's form. It can't tell
whether a status sentence is true or whether an open item is still open; the
re-read that follows step 6's first paragraph is still an agent's, and so is
the list.

## The distillation

`finishing/distillation.md` summarizes the manuscript, one entry for each
chapter and appendix: the Preface, the Introduction, every chapter and every
appendix, fifty units on 2026-11-23 (D-1250; the Epilogue and the Note on
Method, then unnumbered, are chapters 38 and 39 since D-1259). The glossary has no entry. Agents write it and agents check it. It is
not the author's text, the file says so at its head, and where it and the book
differ the book is right. The README links to it for readers, and a session
that needs the book's argument in one read can start there.

**The bookkeeping is `finishing/tools/distillation.py`.** A unit is a
chapter-level heading and the section files under it in `ORDER.tsv`. Each entry
opens with an HTML comment, `<!-- unit: KEY -->`, where the key is the `num`
`ORDER.tsv` gives the chapter file: the file's identity, so it survives a
renumbering, and a comment, so a rendered page does not show it.
`finishing/distillation.tsv` records for each unit a fingerprint of its files
(a sha256 over each file's path and sha256), the commit that state is in, the
date, and who brought the entry up to date. A fingerprint that no longer
matches is the whole staleness test, as it is for a translated edition.
`--check` runs in `check_all.sh`. It fails on a malformed file or record, and
on entries over their target once every unit is up to date ("What an entry
is", rule 8). A stale, missing or orphaned entry is listed and does not fail,
because a chapter changes first and its entry follows.

**The fingerprint says a file changed. It does not say the entry is wrong, and
a match does not say the entry is right.** Deciding the first is the writer's
job below; nothing but a reader decides the second.

### What an entry is

1. One paragraph for a unit, two for the longest; between about 120 and 300
   words. The longest chapters may run to about 370, because cutting a right
   sentence to meet a count is the worse error. A chapter that is a
   placeholder gets a sentence saying so.
2. It says what the chapter claims, what it proposes, and what it leaves open,
   in the book's own terms (floor, own-case rule, bearer, candidate, and so
   on). **The chapter's central proposal is named in plain words.** The test
   case is chapter 12: an outside reader's summary of the proof of 2026-11-22
   called its proposal "statutory limits", and the chapter says "I propose a
   statute that ends ICE."
3. Neutral third person, present tense, with "Stern" as the subject where one
   is needed. No praise, no evaluation, no inference the chapter does not
   draw. A qualification the chapter leans on is kept: "lodged with an adverse
   party" is not "an independent party".
4. **A named real person is credited only with what the chapter itself
   attributes to that person**, on the chapter's citation. This is the
   repository's named-persons rule applied to a summary, where a compressed
   sentence can hand a scholar a claim that is the book's.
5. Quoted words are exact and in typographic quotation marks.
6. No chapter or section numbers in an entry's text. A renumbering changes
   them and changes no fingerprint. Another chapter is named by its title or
   its subject. The `### ` heading does carry the printed number; the tool
   owns it, and `--fix-headings` rewrites it after a renumbering.
7. A count the entry states ("seven tests", "five marks") is recounted against
   the text every time the entry is touched.
8. **The entries together have a target: 7.4 percent of the manuscript's
   word count** (the author's instruction, 2026-11-24, D-1295). The total is
   what matters, and no entry has a quota of its own: a change in one chapter
   may call for more words in its entry and fewer in another's. The
   manuscript's count is the one `render_markdown.py --keys --check` prints;
   the distillation's is the words of the entries' paragraphs, not their
   marker lines, their headings, or the file's opening. On 2026-11-24 that
   is 7.4 percent of 184,586, or 13,659 words. The figure is the share the
   first run had on 2026-11-23, 13,028 words against 177,100. Rule 1's
   "cutting a right sentence to meet a count is the worse error" gives way
   to this target: in the two days after the first run the entries grew by
   11 percent while the book grew by 4, because each proof run added
   sentences and none took any out. `distillation.py --check` prints both
   counts and fails when the entries are over the target and every unit is
   up to date (D-1296); while a unit is stale the excess is reported and
   not failed, because the chapter changes first. When a run ends over the
   target, a writer shortens entries, wherever in the file the words are
   least needed, and a fresh checker reads what was shortened.

### Bringing it up to date

Run as part of "make the proofs", after the first commit, and whenever the
author asks.

1. `distillation.py --stale` lists the units that need work: `stale`,
   `missing` (a new chapter), `unrecorded`, and any `orphan` entry whose
   chapter is gone. Render the manuscript once for the agents to read:
   `render_markdown.py --keys --out <scratch>/book.md`.
2. **A writer** takes each unit, or a group of them. It reads the whole chapter
   in the render, the entry as it stands, and `distillation.py --diff KEY`,
   which shows what changed in the unit's files since the entry was recorded.
   It changes the entry only where a statement in it is now wrong or
   unsupported, or where the chapter's central proposal or a new section's
   point is missing. A typo fix or a moved sentence changes nothing in the
   entry. It writes its entries, in the file's own format, to a parts file
   outside the repository, and says for each unit what it changed and why, or
   that it changed nothing.
3. **A checker** takes every entry the writer changed or added. It is a fresh
   agent, given the entry and the chapter and not the writer's account of
   them. It reads the whole chapter and tests each statement in the entry
   against it: names, counts, who does what, what is proposed, what is left
   open, and each attribution to a named person. It corrects what fails in a
   parts file of its own and reports each correction with the manuscript's
   words. An entry the checker rewrote in substance goes to another checker.
4. `distillation.py --apply PARTSFILE` splices the entries in, by key. **No
   agent edits `distillation.md` directly**: several work at once, and the
   splice is what keeps one from overwriting another. `--fix-headings` brings
   a heading into line after a retitle or a renumbering. An orphan entry is
   deleted by hand, with its record row.
5. Run `names_guard.py`, then `distillation.py --record KEY... --by opus`. The
   tool refuses while a unit's files have uncommitted changes, so that the
   commit it records is one that holds the text the entry was checked against.
6. The DECISIONS row says which entries changed, which were recorded unchanged,
   and which are left stale and why. A unit that cannot be done in the run is
   left stale; `--check` goes on listing it.

**The writer and the checker are Opus subagents, and only Opus** (the author's
instruction, 2026-11-23, D-1250): the Agent tool's `model: "opus"`, whatever
model the session itself runs on. The session runs the tool, splices and
records; it does not write or check an entry itself.

**What the check is worth.** It is one agent reading a chapter against a
paragraph another agent wrote. It is not a human check and nothing in the
record should say it is. The first run, on 2026-11-23, is the calibration: the
same kind of check, run on an outside reader's fifty-paragraph summary of the
proof of 2026-11-22, found at least one misstatement in twenty-five of them.

## The source layout

| file | what it is |
| --- | --- |
| `manuscript/book.tex` | master. Hand-edited. |
| `manuscript/preamble.tex` | all typesetting. Hand-edited; this is the design surface. |
| `manuscript/sections.tex` | the `\input` list. **Generated** by `finishing/tools/gen_book.py` from `sections/ORDER.tsv`. |
| `manuscript/sections/chNN/*.tex` | one file per section, with the Part title pages, the opening verse page and the `\appendix` switch: 233 files on 2026-11-24, 221 of them numbered sections, in `ch00` to `ch40`, `chA` to `chH` and `chZ`. The prose. |
| `finishing/refs.bib` | 816 entries on 2026-11-24, reached from the manuscript by `\autocite{key}`; 815 are cited, and the one that is not is `unsc2016res2334`, kept when D-1093 stopped citing it. Entries nothing cites live in `unused_bibliography.bib`, 354 of them: started at D-111, with later batches at D-137 to D-156, P187, P205, D-640 (152 at once, after the move had lapsed for three weeks), D-773, D-1031, D-1034 and D-1298. An entry goes there when a pass cuts the last sentence citing it; to restore one, move its block back and cite it. Since D-1297 `refs_ledger.py --check`, which runs in `check_all.sh`, lists every entry the manuscript does not cite, reporting and not failing; an entry kept uncited on purpose has a row in `finishing/refs-kept-uncited.tsv` and is counted and not listed. |

Add, remove, or renumber a section and you must re-run `gen_book.py` and
`refresh_order_shas.py`; `check_all.sh` fails if either is stale. You do **not**
have to chase the cross-references: since D-066 they are `\ref{sec:N}`, so LaTeX
regenerates every printed number. Write new ones the same way —
`section~\ref{sec:8.7.7}`, with the tie, so the reference cannot break across a
line — and `check_xrefs.py` will tell you if a number gets typed into the prose
by hand.

**A reference that resolves can still point at the wrong thing.** LaTeX keeps
the printed number right, and `check_xrefs.py` checks only that a reference
resolves and that no number is typed by hand; neither knows whether the target
still says what the citing sentence claims (D-046, D-050). After a section is
cut, split, merged, moved or renumbered, read every citing sentence into it
against its target, with `finishing/tools/xref_pairs.py --out <scratch file>`
printing each beside the target's opening (D-111), and search for worded
pointers ("a later chapter"). Check too whether a citing sentence used the cut
text as its source: P14 (D-050) found that a cut made at P11 had left five dated
claims sourced only by a pointer into prose that no longer held them, and D-052
found two more pointers the same pass's split had stranded.

## Things worth knowing

**Agents working at once share one tree, so each writes only what it was
given.** Shared records (`ledger.tsv`, `DECISIONS.md`, `STATE.md`,
`distillation.md`, the reports) are written by the session from what the agents
report back. No agent reverts a change it did not make, and none runs
`git stash`, `git checkout --` or `git reset` while another is writing. A plain
run of `claims.py`, `tics.py`, `section_stats.py` or `xref_pairs.py` rewrites a
committed report in `finishing/reports/`. On 2026-08-23 a P4 agent reverted, as
a sub-agent's overreach, an edit the session had made at the author's request,
and a P3.5 agent (D-025) ran `git stash` while three others were mid-write.

**`refs.bib` is compiled, so LaTeX validates it.** The first full build failed
on four URLs containing bare `%` inside `note` fields — a comment character in
the `.bbl`, which swallowed the rest of the line — and on `$15/hour`, which
opened math mode. Nothing in `check_all.sh` would ever have caught either. When
editing `refs.bib`, escape `% _ # & $ ^` in prose fields. Do **not** escape them
in `url`, `doi`, or `eprint`: biber emits those inside `\verb` blocks, where an
escape ends up literally in the link.

**Do not escape a quotation mark in `refs.bib`.** A field is delimited by
braces, so a `"` inside it needs nothing; `\"` is LaTeX's diaeresis accent and
takes the next letter with it. Two entries had it, and the PDF had been printing
`Ëvaluating Large Language Models` and `in ẗheory of mind”̈` since the entries
were written. LaTeX raises nothing — both are valid accents — so this is invisible
until someone reads the References. It was found by the first HTML build, which
failed on it, because tex4ht cannot set `ẗ` as text and tried to make a picture
of it instead.

**Quotes inside a bibliography title have to be single, and literal.** biblatex
puts an article title in double quotes, so a nested double quote prints as `””`.
And a title *ending* in `'` meets biblatex's own closing `''`, which TeX's
ligature program reads as `”` followed by `’` — the outer quote inside the inner
one. Writing the characters themselves, `‘` and `’`, has no ligature to form.
Seven titles carried one of these; all seven now read correctly in both builds.

**`\euro` is the one non-base macro `refs.bib` uses**; `preamble.tex` provides a
fallback. Everything else it uses (`\url \S \i \emph \c \v \textsection \L`) is
standard.

**tex4ht turns anything it cannot set as text into an image.** The book has
three such things on purpose: figures 18.1, 24.1 and 29.1, at the ends of
§18.1 and §24.5 and beside Table 29.1, are TikZ (D-895, D-894, D-896; numbers as of D-1068). tex4ht writes each to an SVG through dvisvgm,
and `html_single_file.py` embeds the SVG as a data URI, with the figure's
caption as its alt text. `build_html.sh`
counts the image requests (`--- needs ---` in `book.lg`) and fails unless they
equal the `tikzpicture`s in the manuscript and every one is an SVG. A request
beyond that count means something new was written that tex4ht does not
understand. Read the `--- needs ---` line it prints, which names the page of the
intermediate `.idv` file, not the page of the book.

Four things about a figure that a green build doesn't show:

- **Words in the SVG are outlines.** The words of the picture don't respond to
  ctrl-F in the HTML, and only the caption does.
- **Characters the HTML build's fonts lack print as "x".** That covers `·`, `†`
  and `–` set inside the picture. Write `\textperiodcentered`, `\dag` and
  `\textendash` there.
- **No `\textsuperscript` inside a node.** Once the book has used it (§13.5
  does), a later one inside a `tikzpicture` stops TikZ's path parser with
  "Giving up on this path".
- **Don't write `--` inside a path.** The typography check reads it as an ASCII
  en dash. Write `to`, which draws the same segment.

The Markdown export prints the caption with the figure's number and skips the
picture.

**Bibliography notes in parts (D-1463).** A source cited in several chapters
is cited for something different in each, and its note used to print whole at
the first citation in every one of them. A note may be written in parts:
`\notefor{KEY,KEY}{text}` inside the `note` field, where a KEY is the chapter
file's `num` in `ORDER.tsv`, the key the distillation uses for the same unit.
Text outside any `\notefor` prints at every citation; a part prints where the
citation stands in a chapter its keys name. `gen_book.py` writes
`\bookunit{KEY}` into `sections.tex` before each chapter, and the preamble's
`\notefor` reads it. Where no chapter is set (a translated edition, a part
page, the `--tex` render) every part prints, as the whole note did. A note
with no parts prints whole. `finishing/tools/bibnote_parts.py --check` runs in
`check_all.sh`: it fails on a malformed part, a key that is no chapter's, and
a chapter that cites an entry and would print nothing of its note; it lists a
part tagged for a chapter that no longer cites the entry. `--show KEY` prints
what each citing chapter gets, `--repeats` lists the entries cited in more
than one chapter, and `--apply FILE` splices split notes in, refusing a block
whose words differ from the note it replaces. When a chapter starts citing a
source for something new, add a part or widen a part's keys; a renumbering
changes no key.

**Page-bottom notes (D-906).** `\note{…}` is `\footnote` with a name, for the
four fifths of the main text that is not the spine (`style.md` §4d). It may
hold paragraphs, lists and quotes. A citation or a `\footnote` inside it is the
next footnote in the chapter's series: the macro in `preamble.tex` sets a
`\footnotemark` where the command stands, holds the text back, and sets it as
`\footnotetext[n]` the moment the enclosing footnote ends, with the anchor that
hyperref's optional-argument form does not set, so the marks link. A long note
splits across pages by design, and once one splits TeX holds every later note
of that page over to the next, so a nested note can follow its mark by a page.
`\autocites` is not used inside a note; write `\autocite`. tex4ht has not been
taught the nesting: the HTML proof may set those notes wrongly or fail, and
that stands until someone needs the HTML; the Markdown is read with `--keys`.
`render_markdown.py --check --keys --chapters` is the spine's measure. A note
comes back into the body with `finishing/tools/promote.py N`, named by the
number the default render gives it, as the text stood before the pass merged
(D-916); `--map` lists the numbers and checks them against a render's notes
file first.

**Text on a part's title page (D-688, D-921).** `\partepigraph{…}` and
`\partintro{…}`, each written immediately after `\part{…}` with no blank line
between, are set on the part page under the title: the first as a quote (Part
VII's), the second as a paragraph of the book's own prose (Part IV's, the turn
from §16.7). Anywhere else, or under tex4ht, each is its plain definition, a
quote or a paragraph, so the text is never lost. The Markdown render sets them
the same way under the part heading. `--check --keys --chapters` keys its
table by chapter heading, so a part intro's words are counted with the chapter
before it.

**Look at the proof.** The build succeeding says nothing about whether the page
is right. Two defects in the first successful build were visible only in a
rasterized page and passed every automated check: epigraph stanza breaks were
being dropped, and paragraphs inside a box ran together because `tcolorbox`
zeroes `\parindent`.
