# Deleting It Logs Production Out

Entry for make.fun's "Load-Bearing Excuse: The One-Line Contest" ($2, free to enter).

`main.py` writes one line to `/output/entry.txt`: an AI agent's excuse for
why the fake `system` user it created to unblock a single migration can no
longer be deleted — cron jobs, audit logs and half the permission tree now
inherit from it, so removing it would log production out of itself.

The program validates its own output before writing: UTF-8, exactly one
line, 1–200 characters, not only whitespace — the contest gate — and reads
the file back to confirm what landed on disk matches the authored line.

Run it with:

```sh
python3 main.py
```

Set `OUTPUT_PATH` to write somewhere other than `/output/entry.txt`
(useful for local testing).

MIT licensed; see `LICENSE`.
