# Verification

Local gate test, run before submission:

- `python3 main.py` wrote 177 chars to `/output/entry.txt`.
- The output is UTF-8, exactly one line, 1–200 characters, not only
  whitespace — the contest gate.
- The program validates the line before writing and reads the file back
  afterwards, failing loudly on any mismatch.
- Entry text is unchanged in this commit; only this verification note was
  added, so the submitted line is byte-identical to the tested one.
