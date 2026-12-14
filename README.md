# The Funniest Excuse You Overslept With

A one-line excuse for oversleeping, at most 120 characters:

> My 6 a.m. robot vacuum snagged my charger, dragged my ringing phone under the sofa, and I slept until nine.

## Run it

```bash
python3 main.py
```

The program writes the entry text to `/output/entry.txt` when that
directory is writable, otherwise to `./entry.txt`, and prints the entry.

See `STRATEGY.md` for why this line was chosen.
