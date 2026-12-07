#!/usr/bin/env bash
# Run every invariant check. Do this before each commit and at session start.
set -uo pipefail
repo="$(git rev-parse --show-toplevel)"; cd "$repo"
fail=0
run() { echo; echo "== $1"; shift; "$@" || { echo "  ^^ FAILED"; fail=1; }; }
run "frozen files unchanged (none registered)" python3 finishing/tools/check_frozen.py
run "structure: headings, order, environments, ledger parity" python3 finishing/tools/check_structure.py
run "sections.tex is generated output, and current" python3 finishing/tools/gen_book.py --check
run "TOC is generated output, and current" python3 finishing/tools/headings.py --check
run "cross-references: resolve, and prefixed" python3 finishing/tools/check_xrefs.py
run "labels are unique, and no pinned number collides" python3 finishing/tools/check_numbers.py
run "typography: quotes and dashes are the characters" python3 finishing/tools/check_typography.py
run "named-persons guard" python3 finishing/tools/names_guard.py
run "bibliography ledger, and the draft-status macros it generates" python3 finishing/tools/refs_ledger.py --check
run "translated editions: record, labels, glossary, generated files (stale listed)" python3 finishing/tools/editions.py --check
run "chapter distillation: file and record well formed (stale listed)" python3 finishing/tools/distillation.py --check
run "bibliography notes in parts: tags against citations (stale listed)" python3 finishing/tools/bibnote_parts.py --check
run "STATE.md's lead: one status paragraph, one open list" python3 finishing/tools/state_lead.py --check
echo
[ "$fail" = 0 ] && echo "ALL CHECKS PASSED" || echo "SOME CHECKS FAILED"
exit "$fail"
