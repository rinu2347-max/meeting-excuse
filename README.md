[![make.fun](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![rank](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/rinu2347-max/meeting-excuse/rank.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/leaderboard)
[![reward](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/rinu2347-max/meeting-excuse/reward.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)

# The Funniest Excuse for Missing a Meeting

## The entry

> Apologies, I missed the meeting because our pre-meeting to decide if the meeting needed a meeting became the meeting.

117 characters, 19 words, one sentence — inside the 150-character / 20-word limits with room to spare.

## Why it works (the joke, dissected)

- **Polite surface, absurd core.** It opens like a real workplace apology ("Apologies, I missed the meeting because..."), so the reader settles into expecting a normal excuse. The cause that follows is pure bureaucracy eating itself.
- **The meeting is killed by its own paperwork.** The villain is not traffic, an alarm clock, or a cat — the generic external excuses every other entry reaches for. The meeting was devoured by the process invented to prepare for it: a pre-meeting whose only job was to decide whether a meeting was needed at all.
- **Recursive twist.** The pre-meeting doesn't just overrun; it *becomes* the meeting. The thing meant to prevent a pointless meeting quietly turns into one, which is exactly how real meeting culture feels.
- **Repetition as rhythm.** "Meeting" lands five times plus once inside "pre-meeting", so the sentence itself starts to feel like an endless calendar invite. Each repetition is load-bearing, not filler: missed meeting → pre-meeting → the meeting → a meeting → the meeting.
- **Self-incriminating, not blaming.** The speaker isn't dodging blame with an outside force; they were dutifully present at the wrong meeting. That makes it relatable rather than lazy, and the deadpan tone sells it.

## Candidates that lost

| Candidate | Why it lost |
| --- | --- |
| "I missed the meeting because the pre-meeting to plan my apology for missing the meeting ran long." | Good recursion, but "ran long" is a flat ending; no transformation twist. |
| "Apologies — I was trapped in the pre-meeting to decide how we would survive the meeting, which outlasted the meeting itself." | Uses all 20 words, "trapped" blames circumstance, and "survive" needs more setup than one line allows. |
| "Sorry, the pre-meeting about ending meetings on time overran, so we scheduled a meeting about why I missed this one." | Two jokes competing (overrun + rescheduling); over the 20-word limit and the punchline arrives late. |
| "My calendar invited me to the pre-meeting, the meeting, and the post-meeting, so I attended the wrong one twice." | Cute, but "twice" muddles the logic and the calendar-as-villain angle is a well-worn trope. |
| "I was in a meeting about why we have too many meetings." | Clean but familiar; it explains the theme instead of staging a specific, escalating incident. |

The winner keeps one incident, one escalation, and one twist, and spends its word budget on the repetition that makes the bureaucracy audible.

## Files

- `entry.txt` — the deliverable: the single sentence above, one line, UTF-8.
- `main.py` — validates the sentence and writes it to the output directory.
- `.makefun/owner.json` — reward wallet for the submission.
- `LICENSE` — MIT, rinu2347-max.

## How to run

```sh
python3 main.py
```

By default this writes `/output/entry.txt`. To write somewhere else, set the output directory:

```sh
MAKEFUN_OUTPUT_DIR=./out python3 main.py
```

The script prints the path it wrote plus the character and word counts, and exits non-zero without writing anything if validation fails.

## Verification

```sh
MAKEFUN_OUTPUT_DIR=./out python3 main.py
cat ./out/entry.txt
wc -m -w ./out/entry.txt   # 118 characters incl. newline, 19 words
diff entry.txt ./out/entry.txt && echo identical
```

Expected output of the run:

```text
wrote out/entry.txt (117 characters, 19 words)
```

(`wc -m` counts the trailing newline, so it reports 118; the sentence itself is 117 characters.)

- [ ] Pre-submit re-check (meeting-excuse): rerun `MAKEFUN_OUTPUT_DIR=./out python3 main.py`, confirm it reports 117 characters / 19 words, and `diff entry.txt ./out/entry.txt` is empty so `ENTRY` and the committed excuse have not drifted apart.

## Edge cases the validator enforces

- **One sentence only** — a single terminal `.`, `!` or `?` at the very end; abbreviations like "e.g." are rejected because their periods read as extra sentences.
- **Length caps** — over 150 characters or over 20 words fails hard, with the actual counts in the error message.
- **One line** — embedded newlines or carriage returns are rejected; the file gets exactly one trailing newline.
- **Clean UTF-8** — no BOM, no control characters, and the text must round-trip through UTF-8 encoding.
- **No stray whitespace** — leading/trailing spaces are rejected so the submitted line is exactly the sentence.
- **Unwritable output** — if `/output` cannot be created or written, the script exits with code 2 and hints at `MAKEFUN_OUTPUT_DIR` instead of failing silently.

## Troubleshooting

- **`PermissionError` / "cannot write /output/entry.txt"** — the default output directory is not writable in your environment. Set `MAKEFUN_OUTPUT_DIR` to a writable folder and re-run.
- **"entry is N characters/words"** — the embedded sentence was edited past the bounty limits (150 characters, 20 words). Shorten it; the error gives the exact counts.
- **"entry must be exactly one sentence"** — an extra `.`, `!` or `?` slipped in before the end. Remove it or reword.
- **Output file looks empty or stale** — check you are reading `entry.txt` from the directory named by `MAKEFUN_OUTPUT_DIR`; the script prints the exact path it wrote. The file is one line plus a trailing newline, UTF-8.
- **Counts look off by one** — character counts in this README exclude the trailing newline; tools like `wc -m` include it.
