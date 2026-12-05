# The activation test's run scripts

These scripts ran and classed spec 004's activation cases. They ran from a
folder outside the repository, which spec 004's record calls `<runs>`, and are
copied here unchanged. `classify.py` is the version after 004-01's review.

- `run_suite.sh <package-copy> <model> <runs> <max-cost-usd> <out-dir> <tag>`
  runs every case in `evals/activation/`, four at a time and under the cost
  ceiling, and copies each run's `trace.jsonl` to
  `<out-dir>/<tag>-traces/<case>.run<N>.trace.jsonl`.
- `run_case.sh <package-copy> <case> <model> <runs> <out-dir> <tag>` runs one
  case. It passes no `-j 4`, `--max-cost-usd` or `--threshold 0`, so it has no
  cost ceiling. It copies each trace to `<out-dir>/<tag>.run<N>.trace.jsonl`.
- `classify.py <traces-dir> <label>` classes each `*.trace.jsonl` in
  `<traces-dir>` by slice 004-01's rules and writes
  `<traces-dir>/../<label>-classes.json`. It reads the case number from the
  first two characters of each file name. `run_suite.sh`'s names start with
  it. For `run_case.sh`'s, start `<tag>` with the case number, such as
  `05-retry`.
- `python3 run_table.py <counted-dir> <out.md>` writes the per-run table. It
  has no executable bit, as copied. It expects these in `<counted-dir>`:
  - `sonnet-5-5.json` and `opus-5-5.json`;
  - their `-traces/` folders;
  - `sonnet-classes.json` and `opus-classes.json`.
- `summarize.py <trace>...` prints each run's first pick and its turn, its
  `Agent` calls and its result. That is the probe's view.

**The package copy.** Copy `hosts/claude` outside the repository. Then copy
`evals/activation/` into it at the same path, since `--eval-dir` must be below
the plugin. The scripts pass `--keep-temp`, which keeps each run's folder, so
they can copy its trace.

**The output folder.** Give `<out-dir>` as an absolute path. Both scripts make
it and read back from it in the starting folder, but `claude` writes its JSON
and debug log after the scripts `cd` into the package copy.

**Cases.** `claude plugin eval --help` says it runs
`<eval dir>/**/case.yaml` or `prompt.md` with `graders/*.md`. This folder has
neither, so it should not be read as a case. No run has had it in place yet,
so the first rerun should confirm the suite still has ten cases.
