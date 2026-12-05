---
slice: 004-02 — the six-or-three call
pass: compliance
verdict: pass
reviewer: jig:reviewer
reviewed_at: 2026-12-05T03:19:55Z
prompt_source: review.py implementation, then a re-check by the same reviewer
---

Compliance pass on a re-check by the same reviewer, not a fresh review.

First review (needs-changes): one blocker. The evidence still said the ADR-0003 note waited on Julien's go-ahead, though the same commit appended it, so AC 7's condition was not evidenced. Three more findings:
- the release plan's "all 160 runs picked the expected skill first" is wrong for prompts 9 and 10, which expect no pick;
- the scripts' README gave the case rule with no source, and no run has had `tools/` under `--eval-dir`;
- "runs one case the same way" missed `run_case.sh`'s flags, its trace names and `classify.py`'s file-name rule.

Nits: `run_table.py`'s mode and unused lines, and the ADR note's "this kill criterion". Notes: deviation 1 should say the scripts went inside `evals/activation/`, not beside it, and the code-revision paragraph should say what was observed.

Fixes (81e7700):
- The evidence quotes the go-ahead, with its date.
- The release plan says the runs were hits: 128 of 128 on prompts 1 to 8, and no coaster pick or hat in the 32 runs of prompts 9 and 10.
- The README cites `claude plugin eval --help`, says the rule is untested here, and gives `run_case.sh`'s differences and `classify.py`'s rule.
- Deviations 1 and 4, and the code-revision paragraph.
- `run_table.py` stays as copied, and the ADR note stays as Julien approved it, each with its reason.

Re-check (pass): all four findings resolved, and the two items left are acceptable. One optional nit, the README showing `run_table.py` without `python3`, fixed in 50db100.
