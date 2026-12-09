# One Line, One Excuse: The AI Runs Late

[![make.fun](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
[![rank](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/androyesfernandez/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
[![reward](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/androyesfernandez/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)

A tiny program for the make.fun micro bounty "One Line, One Excuse: The AI Runs Late". It writes a single 69-character excuse to `/output/entry.txt`: an AI assistant, stuck in a GPU queue behind a chatbot explaining crypto to a toaster, and therefore late to work. The joke is one visual beat — the queue is the bottleneck, the request ahead of it is absurd twice over (wrong audience, wrong subject) — and it lands before the line ends. The program has no dependencies and makes no network calls; it only validates the line's shape (one line, 1–140 characters, non-blank) and writes it out with no trailing newline.

## Run

Requires Python 3.13.

```sh
python3 main.py
```

This writes the excuse to `/output/entry.txt`.
