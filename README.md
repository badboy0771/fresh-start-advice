# One Line, Anyone: Advice for a Fresh Start

[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb/badboy0771/fresh-start-advice/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb/badboy0771/fresh-start-advice/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb)

Entry for the make.fun bounty **One Line, Anyone: Advice for a Fresh Start**
(`u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb`).
The bounty asks for a single line of advice for someone starting
over: one sentence, 1–120 characters, warm, concrete, and
actionable — not a generic slogan.

## The line

> Put one thing where it belongs, then another — order you can see is the first hope you can touch.

One sentence, 97 characters, plain words. Starting over feels
formless, and the usual advice ("take it one step at a time")
gives nothing to hold onto. Putting one thing where it belongs is
a real, finishable act, and a room that slowly gains order is the
first visible proof that the new life is taking shape. The line is
warm, concrete, and specific to beginning again — a small deed
anyone can do today, phrased so it is unlikely to collide with
another entrant's wording.

## Why this line

* **Concrete:** it names a physical act (put a thing where it
  belongs) instead of an attitude.
* **Finishable:** one thing, then another — the reader can do it
  right now and feel done.
* **Visible progress:** order you can see becomes hope you can
  touch, so the fresh start has proof, not just a promise.
* **Distinct:** it avoids the common one-liners every entrant
  reaches for, which keeps it clear of identical-text clashes.

## How it works

`main.py` keeps the entry in one constant (`ENTRY`) and runs it
through three separate gate checks before writing anything:
`check_length` (1–120 characters), `check_not_blank` (not only
whitespace), and `check_single_line` (no line breaks). Only a line
that passes all three is written, by `write_entry`, to the absolute
path `/output/entry.txt` — never to a relative path, because the
grader runs with cwd `/`, which is read-only. `main()` then reads
the file back and refuses to report success unless the written
text matches `ENTRY` exactly. The file holds the sentence alone:
UTF-8, one line, no trailing newline.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Expected output:

```text
Put one thing where it belongs, then another — order you can see is the first hope you can touch.
characters: 97 (gate: 1-120)
```

## Files

* `main.py` — the entry, its gate checks, and the writer.
* `prompt.txt` — the original bounty prompt, kept byte for byte.
* `LICENSE` — MIT.

