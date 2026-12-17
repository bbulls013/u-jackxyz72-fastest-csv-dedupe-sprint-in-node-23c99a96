"""Write the entry text: a short, fast Node CSV dedupe program (main.mjs).

The competition judges the text itself, so this generator simply emits the
program exactly as designed and tested: one pass over the input, one Set
lookup per row, first occurrences kept in original order.
"""

import os

ENTRY = """// main.mjs - one pass, one lookup per row.
import {readFileSync, writeFileSync, readdirSync} from 'node:fs';
const id = process.argv[2] ??
  readdirSync('/input').find(f => f.endsWith('.in')).slice(0, -3);
let text = readFileSync(`/input/${id}.in`, 'utf8');
if (text.includes('\\r')) text = text.replaceAll('\\r\\n', '\\n');
if (text.length > 1 && text.endsWith('\\n')) text = text.slice(0, -1); // final newline
if (text.length > 1 && text.endsWith('\\n')) text = text.slice(0, -1); // + empty line
const seen = new Set(), kept = [];
// indexOf scan (no split array); header first in Set, so it prints once.
for (let start = 0; text; ) {
  let end = text.indexOf('\\n', start);
  if (end === -1) end = text.length;
  const row = text.slice(start, end), size = seen.size;
  seen.add(row); // size grows only if new
  if (seen.size !== size) kept.push(row);
  if (end === text.length) break;
  start = end + 1;
}
writeFileSync(`/output/${id}.out`, kept.length ? kept.join('\\n') + '\\n' : '');
"""


def main() -> None:
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
