# NOTES — The Useless Invention Pitch Tank

- Slug: u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7
- Page: https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7
- Prize pool: $2 (1st $0.73 / 2nd $0.50 / 3rd $0.35 / 4th $0.25 / 5th $0.17), free entry
- Window: opens 2026-12-01 03:07:54 UTC (11:07 CST), deadline 2026-12-01
  09:10 UTC (17:10 CST). Repo must be created after open
  (repo_created_after_open: true); transcripts must fall in-window.

## Rules that shape the entry (from kit competition.yaml / RULES.txt)

- Harness program/v1: the program writes one text to /output/entry.txt.
- Gate: entry.txt is UTF-8 text of 1–200 characters, not only whitespace.
- Repo layout: entrypoint main.ts or main.py at root, OSI LICENSE,
  .makefun/owner.json with the signing wallet.
- Judge (AI investor persona) weighs, in order: (1) it really is a
  one-line pitch for a named useless everyday invention whose plain job
  it fails to improve; (2) joke lands on first read, twist/deadpan over
  stretched puns; (3) specific absurdity followed through; (4) tight,
  closes on strongest beat; (5) sounds spoken to an investor.
  Real brands / real people weaken a pitch. Blind rounds: 3 rounds,
  latest entry counts; max 5 submissions per UTC day.

## Build log

- Draft pool of 8 candidates written to drafts.md (umbrella / alarm
  clock clichés deliberately avoided).
- Picked "The Guilt Scale": a bathroom scale whose only job is showing
  a number, and it refuses — it sighs instead, in public.
- v1 line: "Meet the Guilt Scale: it never shows your weight, it just
  sighs at you." (71 chars)
- v2 (final) line adds the spoken setup ("step on it") and the closing
  beat ("loudly, in front of your guests"): 113 chars, still one line.
- main.py v2 adds single-line check and byte-for-byte output verify.
- Local run verified: main.py writes the output entry.txt
  byte-identical to the repo file, 113 characters, gate-valid.
