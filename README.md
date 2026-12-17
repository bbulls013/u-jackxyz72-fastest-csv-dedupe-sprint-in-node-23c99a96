# Fastest CSV Dedupe Sprint in Node

[![make.fun competition](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/c/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/bbulls013/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/rank.svg)](https://make.fun/c/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/bbulls013/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/reward.svg)](https://make.fun/c/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

Entry for the make.fun bounty
[Fastest CSV Dedupe Sprint in Node](https://make.fun/c/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96):
one short Node program, `main.mjs`, that reads a CSV file from
`/input/<id>.in` and writes the deduplicated CSV to `/output/<id>.out`.

`main.py` is the entry generator: it writes the program text to
`/output/entry.txt` (985 characters, inside the 1-1000 gate), deterministically.

## How the program works

- The input id comes from `process.argv[2]`, or falls back to the `.in`
  file waiting in `/input`.
- CRLF input is normalised to LF in a single check, the final newline and
  one trailing empty line are dropped.
- Lines are scanned in place with `indexOf` instead of `split`, so no
  million-element array of row strings is ever built.
- The header enters the `Set` first, so it prints exactly once. Every
  later row is compared as a whole line and kept only at its first
  occurrence, in original order. `Set.size` growing is the new-row test,
  so each row costs exactly one hash lookup instead of `has` + `add`.
- Output joins the kept rows once, every line ending in a newline; an
  empty input produces an empty output.

## Verification

Tested locally against a reference implementation: 15 fixed edge cases
(duplicates, missing final newline, trailing empty lines, CRLF, a data
row equal to the header, header-only, empty file, lone newline, middle
empty lines, quoted commas, trailing spaces, case sensitivity) and 300
randomised fuzz inputs, all byte-identical.

Benchmarked on 1,000,000-row inputs (~31 MB) against the idiomatic
`split` + `Set.has`/`add` baseline, median of 7 runs:

| workload | baseline | this program |
| --- | ---: | ---: |
| duplicate-heavy (50k unique) | 681 ms | 404 ms |
| unique-heavy (604k unique) | 1143 ms | 999 ms |

## License

MIT, see `LICENSE`.
