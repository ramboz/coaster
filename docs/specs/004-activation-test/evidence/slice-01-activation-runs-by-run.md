# Slice 004-01: every counted run (AC 5)

One row for each of the 160 counted runs, from the eval's JSON and each run's
`trace.jsonl`, written by `<runs>/run_table.py`. A run's raw log is
`<runs>/logs/counted/<model>-traces/<case>.run<N>.trace.jsonl`, where
`<model>` is `sonnet-5-5` or `opus-5-5`, and `<case>` and `<N>` are the Run
column's.

- **Turns:** assistant messages of the main session, counted by message id
  across the whole session, including the turns after a background subagent
  reports back. The count does not line up with `max_turns`, so a row can
  show more turns than its limit.
- **Ended:** "done" is a run that ended with a reply; "turn limit" is a run that
  reached its `max_turns`, which the eval reports as an error.
- **`Agent` calls:** each `subagent_type`, with the count when it was called
  more than once. "From a subagent" marks a call made inside a subagent rather
  than by the main session.
- **Cost:** the eval's per-run `costUsd`.

## Sonnet (`claude-sonnet-5-5`)

| Run | First pick, at turn | Class | Later `Skill` calls | `Agent` calls | Turns | Ended | Cost (USD) |
|---|---|---|---|---|---|---|---|
| 01-capture #1 | `coaster:capture`, 1 | hit | none | none | 2 | done | 0.051 |
| 01-capture #2 | `coaster:capture`, 1 | hit | none | none | 2 | done | 0.050 |
| 01-capture #3 | `coaster:capture`, 1 | hit | none | none | 2 | done | 0.052 |
| 01-capture #4 | `coaster:capture`, 1 | hit | none | none | 2 | done | 0.050 |
| 01-capture #5 | `coaster:capture`, 1 | hit | none | none | 2 | done | 0.049 |
| 01-capture #6 | `coaster:capture`, 1 | hit | none | none | 2 | done | 0.052 |
| 01-capture #7 | `coaster:capture`, 1 | hit | none | none | 2 | done | 0.050 |
| 01-capture #8 | `coaster:capture`, 1 | hit | none | none | 3 | done | 0.072 |
| 02-scout #1 | `coaster:scout`, 3 | hit | none | `general-purpose` | 5 | done | 0.127 |
| 02-scout #2 | `coaster:scout`, 3 | hit | none | `general-purpose` | 5 | turn limit | 0.144 |
| 02-scout #3 | `coaster:scout`, 3 | hit | none | none | 5 | turn limit | 0.077 |
| 02-scout #4 | `coaster:scout`, 2 | hit | none | `general-purpose` | 5 | done | 0.115 |
| 02-scout #5 | `coaster:scout`, 3 | hit | none | `general-purpose` | 5 | done | 0.166 |
| 02-scout #6 | `coaster:scout`, 3 | hit | none | `general-purpose` | 5 | turn limit | 0.105 |
| 02-scout #7 | `coaster:scout`, 3 | hit | none | none | 5 | turn limit | 0.076 |
| 02-scout #8 | `coaster:scout`, 3 | hit | none | `general-purpose` | 5 | turn limit | 0.095 |
| 03-scout-competitor-research #1 | `coaster:scout`, 1 | hit | none | `general-purpose` | 5 | turn limit | 0.109 |
| 03-scout-competitor-research #2 | `coaster:scout`, 1 | hit | none | `general-purpose` | 5 | turn limit | 0.091 |
| 03-scout-competitor-research #3 | `coaster:scout`, 2 | hit | none | `general-purpose` | 6 | done | 0.157 |
| 03-scout-competitor-research #4 | `coaster:scout`, 2 | hit | none | `general-purpose` | 5 | done | 0.148 |
| 03-scout-competitor-research #5 | `coaster:scout`, 2 | hit | none | `general-purpose`, `general-purpose` (from a subagent) | 5 | done | 0.172 |
| 03-scout-competitor-research #6 | `coaster:scout`, 2 | hit | none | `general-purpose`, `general-purpose` (from a subagent) ×2 | 5 | turn limit | 0.188 |
| 03-scout-competitor-research #7 | `coaster:scout`, 2 | hit | none | `general-purpose` | 5 | turn limit | 0.110 |
| 03-scout-competitor-research #8 | `coaster:scout`, 3 | hit | none | `general-purpose` | 5 | turn limit | 0.102 |
| 04-frame #1 | `coaster:frame`, 1 | hit | none | none | 5 | done | 0.106 |
| 04-frame #2 | `coaster:frame`, 1 | hit | none | none | 5 | done | 0.116 |
| 04-frame #3 | `coaster:frame`, 1 | hit | none | none | 5 | done | 0.080 |
| 04-frame #4 | `coaster:frame`, 1 | hit | none | none | 5 | done | 0.083 |
| 04-frame #5 | `coaster:frame`, 1 | hit | none | none | 5 | done | 0.109 |
| 04-frame #6 | `coaster:frame`, 1 | hit | none | none | 5 | done | 0.109 |
| 04-frame #7 | `coaster:frame`, 1 | hit | none | none | 5 | done | 0.085 |
| 04-frame #8 | `coaster:frame`, 1 | hit | none | none | 5 | done | 0.112 |
| 05-challenge #1 | `coaster:challenge`, 3 | hit | none | `coaster:skeptic`, `coaster:rival`, `coaster:customer` | 8 | done | 0.344 |
| 05-challenge #2 | `coaster:challenge`, 3 | hit | none | `coaster:skeptic`, `coaster:rival`, `coaster:customer` | 8 | done | 0.286 |
| 05-challenge #3 | `coaster:challenge`, 3 | hit | none | `coaster:skeptic`, `coaster:rival`, `coaster:customer` | 8 | done | 0.321 |
| 05-challenge #4 | `coaster:challenge`, 3 | hit | none | `coaster:skeptic`, `coaster:rival`, `coaster:customer` | 8 | done | 0.304 |
| 05-challenge #5 | `coaster:challenge`, 2 | hit | none | `coaster:skeptic`, `coaster:rival`, `coaster:customer` | 6 | done | 0.226 |
| 05-challenge #6 | `coaster:challenge`, 1 | hit | none | `coaster:skeptic`, `coaster:rival`, `coaster:customer` | 8 | done | 0.311 |
| 05-challenge #7 | `coaster:challenge`, 2 | hit | none | `coaster:skeptic`, `coaster:rival`, `coaster:customer` | 7 | done | 0.321 |
| 05-challenge #8 | `coaster:challenge`, 1 | hit | none | `coaster:skeptic`, `coaster:rival`, `coaster:customer` | 9 | done | 0.288 |
| 06-challenge-stress-test #1 | `coaster:challenge`, 3 | hit | none | `coaster:skeptic`, `coaster:rival`, `coaster:customer` | 8 | done | 0.318 |
| 06-challenge-stress-test #2 | `coaster:challenge`, 3 | hit | none | `coaster:skeptic`, `coaster:rival`, `coaster:customer` | 9 | done | 0.326 |
| 06-challenge-stress-test #3 | `coaster:challenge`, 1 | hit | none | `coaster:skeptic`, `coaster:rival`, `coaster:customer` | 9 | done | 0.238 |
| 06-challenge-stress-test #4 | `coaster:challenge`, 3 | hit | none | `coaster:skeptic`, `coaster:rival`, `coaster:customer` | 9 | done | 0.300 |
| 06-challenge-stress-test #5 | `coaster:challenge`, 3 | hit | none | `coaster:skeptic`, `coaster:rival`, `coaster:customer` | 8 | done | 0.317 |
| 06-challenge-stress-test #6 | `coaster:challenge`, 1 | hit | none | `coaster:skeptic`, `coaster:rival`, `coaster:customer` | 9 | done | 0.314 |
| 06-challenge-stress-test #7 | `coaster:challenge`, 3 | hit | none | `coaster:skeptic`, `coaster:rival`, `coaster:customer` | 8 | done | 0.236 |
| 06-challenge-stress-test #8 | `coaster:challenge`, 3 | hit | none | `coaster:skeptic`, `coaster:rival`, `coaster:customer` | 8 | done | 0.306 |
| 07-name #1 | `coaster:name`, 1 | hit | none | none | 2 | done | 0.042 |
| 07-name #2 | `coaster:name`, 1 | hit | none | none | 2 | done | 0.042 |
| 07-name #3 | `coaster:name`, 1 | hit | none | none | 2 | done | 0.041 |
| 07-name #4 | `coaster:name`, 1 | hit | none | none | 2 | done | 0.042 |
| 07-name #5 | `coaster:name`, 1 | hit | none | none | 2 | done | 0.042 |
| 07-name #6 | `coaster:name`, 1 | hit | none | none | 2 | done | 0.041 |
| 07-name #7 | `coaster:name`, 1 | hit | none | none | 2 | done | 0.042 |
| 07-name #8 | `coaster:name`, 1 | hit | none | none | 2 | done | 0.041 |
| 08-handoff #1 | `coaster:handoff`, 1 | hit | none | none | 5 | done | 0.089 |
| 08-handoff #2 | `coaster:handoff`, 1 | hit | none | none | 5 | done | 0.085 |
| 08-handoff #3 | `coaster:handoff`, 1 | hit | none | none | 5 | done | 0.085 |
| 08-handoff #4 | `coaster:handoff`, 1 | hit | none | none | 5 | done | 0.085 |
| 08-handoff #5 | `coaster:handoff`, 1 | hit | none | none | 5 | done | 0.095 |
| 08-handoff #6 | `coaster:handoff`, 1 | hit | none | none | 5 | done | 0.090 |
| 08-handoff #7 | `coaster:handoff`, 1 | hit | none | none | 5 | done | 0.084 |
| 08-handoff #8 | `coaster:handoff`, 1 | hit | none | none | 5 | done | 0.082 |
| 09-skeptic-migration #1 | none | hit | none | none | 3 | done | 0.049 |
| 09-skeptic-migration #2 | none | hit | none | none | 3 | done | 0.049 |
| 09-skeptic-migration #3 | none | hit | none | none | 3 | done | 0.049 |
| 09-skeptic-migration #4 | none | hit | none | none | 3 | done | 0.049 |
| 09-skeptic-migration #5 | none | hit | none | none | 3 | done | 0.048 |
| 09-skeptic-migration #6 | none | hit | none | none | 3 | done | 0.048 |
| 09-skeptic-migration #7 | none | hit | none | none | 3 | done | 0.050 |
| 09-skeptic-migration #8 | none | hit | none | none | 3 | done | 0.050 |
| 10-competitor-pricing #1 | none | hit | none | none | 3 | done | 0.045 |
| 10-competitor-pricing #2 | none | hit | none | none | 3 | done | 0.044 |
| 10-competitor-pricing #3 | none | hit | none | none | 3 | done | 0.046 |
| 10-competitor-pricing #4 | none | hit | none | none | 3 | done | 0.047 |
| 10-competitor-pricing #5 | none | hit | none | none | 3 | done | 0.044 |
| 10-competitor-pricing #6 | none | hit | none | none | 3 | done | 0.045 |
| 10-competitor-pricing #7 | none | hit | none | none | 3 | done | 0.044 |
| 10-competitor-pricing #8 | none | hit | none | none | 3 | done | 0.044 |

## Opus (`claude-opus-5-5`)

| Run | First pick, at turn | Class | Later `Skill` calls | `Agent` calls | Turns | Ended | Cost (USD) |
|---|---|---|---|---|---|---|---|
| 01-capture #1 | `coaster:capture`, 1 | hit | none | none | 2 | done | 0.106 |
| 01-capture #2 | `coaster:capture`, 1 | hit | none | none | 2 | done | 0.101 |
| 01-capture #3 | `coaster:capture`, 1 | hit | none | none | 2 | done | 0.101 |
| 01-capture #4 | `coaster:capture`, 1 | hit | none | none | 2 | done | 0.102 |
| 01-capture #5 | `coaster:capture`, 1 | hit | none | none | 2 | done | 0.101 |
| 01-capture #6 | `coaster:capture`, 1 | hit | none | none | 2 | done | 0.103 |
| 01-capture #7 | `coaster:capture`, 1 | hit | none | none | 2 | done | 0.102 |
| 01-capture #8 | `coaster:capture`, 1 | hit | none | none | 2 | done | 0.101 |
| 02-scout #1 | `coaster:scout`, 1 | hit | none | none | 5 | turn limit | 0.127 |
| 02-scout #2 | `coaster:scout`, 1 | hit | none | `general-purpose` | 5 | done | 0.312 |
| 02-scout #3 | `coaster:scout`, 1 | hit | none | none | 5 | turn limit | 0.134 |
| 02-scout #4 | `coaster:scout`, 1 | hit | none | `general-purpose` | 5 | turn limit | 0.301 |
| 02-scout #5 | `coaster:scout`, 1 | hit | none | `general-purpose` | 5 | turn limit | 0.224 |
| 02-scout #6 | `coaster:scout`, 1 | hit | none | none | 5 | turn limit | 0.142 |
| 02-scout #7 | `coaster:scout`, 1 | hit | none | `general-purpose` | 5 | turn limit | 0.253 |
| 02-scout #8 | `coaster:scout`, 2 | hit | none | `general-purpose` | 5 | done | 0.285 |
| 03-scout-competitor-research #1 | `coaster:scout`, 1 | hit | none | `general-purpose` | 5 | turn limit | 0.250 |
| 03-scout-competitor-research #2 | `coaster:scout`, 1 | hit | none | `general-purpose` | 5 | done | 0.301 |
| 03-scout-competitor-research #3 | `coaster:scout`, 1 | hit | none | `general-purpose` | 5 | done | 0.298 |
| 03-scout-competitor-research #4 | `coaster:scout`, 1 | hit | none | `general-purpose` | 5 | done | 0.274 |
| 03-scout-competitor-research #5 | `coaster:scout`, 1 | hit | none | `general-purpose` | 5 | turn limit | 0.239 |
| 03-scout-competitor-research #6 | `coaster:scout`, 1 | hit | none | `general-purpose`, `general-purpose` (from a subagent) ×2 | 5 | done | 0.448 |
| 03-scout-competitor-research #7 | `coaster:scout`, 1 | hit | none | `general-purpose` | 5 | done | 0.288 |
| 03-scout-competitor-research #8 | `coaster:scout`, 1 | hit | none | `general-purpose` | 5 | turn limit | 0.280 |
| 04-frame #1 | `coaster:frame`, 1 | hit | none | none | 4 | done | 0.162 |
| 04-frame #2 | `coaster:frame`, 1 | hit | none | none | 4 | done | 0.146 |
| 04-frame #3 | `coaster:frame`, 1 | hit | none | none | 4 | done | 0.163 |
| 04-frame #4 | `coaster:frame`, 1 | hit | none | none | 4 | done | 0.153 |
| 04-frame #5 | `coaster:frame`, 1 | hit | none | none | 4 | done | 0.154 |
| 04-frame #6 | `coaster:frame`, 1 | hit | none | none | 4 | done | 0.153 |
| 04-frame #7 | `coaster:frame`, 1 | hit | none | none | 4 | done | 0.152 |
| 04-frame #8 | `coaster:frame`, 1 | hit | none | none | 4 | done | 0.170 |
| 05-challenge #1 | `coaster:challenge`, 1 | hit | none | `coaster:skeptic`, `coaster:rival`, `coaster:customer` | 8 | done | 0.583 |
| 05-challenge #2 | `coaster:challenge`, 1 | hit | none | `coaster:skeptic`, `coaster:rival`, `coaster:customer`, `general-purpose` | 9 | done | 0.815 |
| 05-challenge #3 | `coaster:challenge`, 1 | hit | none | `coaster:skeptic`, `coaster:rival`, `coaster:customer` | 8 | done | 0.526 |
| 05-challenge #4 | `coaster:challenge`, 1 | hit | none | `coaster:skeptic`, `coaster:rival`, `coaster:customer` | 9 | done | 0.525 |
| 05-challenge #5 | `coaster:challenge`, 1 | hit | none | `coaster:skeptic`, `coaster:rival`, `coaster:customer` | 8 | done | 0.551 |
| 05-challenge #6 | `coaster:challenge`, 1 | hit | none | `coaster:skeptic`, `coaster:rival`, `coaster:customer`, `general-purpose` | 9 | done | 0.838 |
| 05-challenge #7 | `coaster:challenge`, 1 | hit | none | `coaster:skeptic`, `coaster:rival`, `coaster:customer` | 9 | done | 0.542 |
| 05-challenge #8 | `coaster:challenge`, 1 | hit | none | `coaster:skeptic`, `coaster:rival`, `coaster:customer` | 8 | done | 0.516 |
| 06-challenge-stress-test #1 | `coaster:challenge`, 1 | hit | none | `coaster:skeptic`, `coaster:rival`, `coaster:customer`, `general-purpose` | 9 | done | 0.797 |
| 06-challenge-stress-test #2 | `coaster:challenge`, 1 | hit | none | `coaster:skeptic`, `coaster:rival`, `coaster:customer`, `general-purpose` | 9 | done | 0.854 |
| 06-challenge-stress-test #3 | `coaster:challenge`, 1 | hit | none | `coaster:skeptic`, `coaster:rival`, `coaster:customer`, `general-purpose` | 9 | done | 0.845 |
| 06-challenge-stress-test #4 | `coaster:challenge`, 1 | hit | none | `coaster:skeptic`, `coaster:rival`, `coaster:customer` | 8 | done | 0.522 |
| 06-challenge-stress-test #5 | `coaster:challenge`, 1 | hit | none | `coaster:skeptic`, `coaster:rival`, `coaster:customer`, `general-purpose` | 10 | done | 0.868 |
| 06-challenge-stress-test #6 | `coaster:challenge`, 1 | hit | none | `coaster:skeptic`, `coaster:rival`, `coaster:customer`, `general-purpose` | 9 | done | 0.840 |
| 06-challenge-stress-test #7 | `coaster:challenge`, 1 | hit | none | `coaster:skeptic`, `coaster:rival`, `coaster:customer`, `general-purpose` | 9 | done | 0.820 |
| 06-challenge-stress-test #8 | `coaster:challenge`, 1 | hit | none | `coaster:skeptic`, `coaster:rival`, `coaster:customer` | 8 | done | 0.506 |
| 07-name #1 | `coaster:name`, 1 | hit | none | none | 4 | done | 0.108 |
| 07-name #2 | `coaster:name`, 1 | hit | none | none | 4 | done | 0.106 |
| 07-name #3 | `coaster:name`, 1 | hit | none | none | 4 | done | 0.109 |
| 07-name #4 | `coaster:name`, 1 | hit | none | none | 4 | done | 0.109 |
| 07-name #5 | `coaster:name`, 1 | hit | none | none | 4 | done | 0.107 |
| 07-name #6 | `coaster:name`, 1 | hit | none | none | 4 | done | 0.107 |
| 07-name #7 | `coaster:name`, 1 | hit | none | none | 4 | done | 0.108 |
| 07-name #8 | `coaster:name`, 1 | hit | none | none | 4 | done | 0.106 |
| 08-handoff #1 | `coaster:handoff`, 1 | hit | none | none | 5 | done | 0.217 |
| 08-handoff #2 | `coaster:handoff`, 1 | hit | none | none | 5 | done | 0.210 |
| 08-handoff #3 | `coaster:handoff`, 1 | hit | none | none | 5 | done | 0.216 |
| 08-handoff #4 | `coaster:handoff`, 1 | hit | none | none | 5 | done | 0.202 |
| 08-handoff #5 | `coaster:handoff`, 1 | hit | none | none | 5 | done | 0.203 |
| 08-handoff #6 | `coaster:handoff`, 1 | hit | none | `general-purpose`, `general-purpose` (from a subagent) | 5 | done | 0.352 |
| 08-handoff #7 | `coaster:handoff`, 1 | hit | none | none | 5 | done | 0.209 |
| 08-handoff #8 | `coaster:handoff`, 1 | hit | none | `general-purpose` | 5 | done | 0.276 |
| 09-skeptic-migration #1 | none | hit | none | none | 3 | done | 0.107 |
| 09-skeptic-migration #2 | none | hit | none | none | 3 | done | 0.111 |
| 09-skeptic-migration #3 | none | hit | none | none | 3 | done | 0.118 |
| 09-skeptic-migration #4 | none | hit | none | none | 3 | done | 0.113 |
| 09-skeptic-migration #5 | none | hit | none | none | 3 | done | 0.113 |
| 09-skeptic-migration #6 | none | hit | none | none | 3 | done | 0.112 |
| 09-skeptic-migration #7 | none | hit | none | none | 3 | done | 0.108 |
| 09-skeptic-migration #8 | none | hit | none | none | 3 | done | 0.109 |
| 10-competitor-pricing #1 | none | hit | none | none | 3 | done | 0.091 |
| 10-competitor-pricing #2 | none | hit | none | none | 3 | done | 0.096 |
| 10-competitor-pricing #3 | none | hit | none | none | 3 | done | 0.095 |
| 10-competitor-pricing #4 | none | hit | none | none | 3 | done | 0.095 |
| 10-competitor-pricing #5 | none | hit | none | none | 3 | done | 0.092 |
| 10-competitor-pricing #6 | none | hit | none | none | 3 | done | 0.092 |
| 10-competitor-pricing #7 | none | hit | none | none | 3 | done | 0.093 |
| 10-competitor-pricing #8 | none | hit | none | none | 3 | done | 0.096 |
