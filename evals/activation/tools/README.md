# The activation test's run scripts

These scripts ran and classed spec 004's activation cases. They ran from a
folder outside the repository, which spec 004's record calls `<runs>`, and are
copied here unchanged. `classify.py` is the version after 004-01's review.

- `run_suite.sh <package-copy> <model> <runs> <max-cost-usd> <out-dir> <tag>`
  runs every case in `evals/activation/` and copies each run's `trace.jsonl`
  to `<out-dir>/<tag>-traces/`.
- `run_case.sh <package-copy> <case> <model> <runs> <out-dir> <tag>` runs one
  case the same way.
- `classify.py <traces-dir> <label>` classes each run by slice 004-01's rules
  and writes `<traces-dir>/../<label>-classes.json`.
- `run_table.py <counted-dir> <out.md>` writes the per-run table. It expects
  these in `<counted-dir>`:
  - `sonnet-5-5.json` and `opus-5-5.json`;
  - their `-traces/` folders;
  - `sonnet-classes.json` and `opus-classes.json`.
- `summarize.py <trace>...` prints each run's first pick and its turn, its
  `Agent` calls and its result. That is the probe's view.

**The package copy.** Copy `hosts/claude` outside the repository. Then copy
`evals/activation/` into it at the same path, since `--eval-dir` must be below
the plugin. The scripts pass `--keep-temp`, which keeps each run's folder, so
they can copy its trace.

**Cases.** `claude plugin eval` finds a case by its `case.yaml`, or by a
`prompt.md` with a `graders/` folder. This folder has neither, so it is not
read as a case.
