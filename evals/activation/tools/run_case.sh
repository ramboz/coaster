#!/usr/bin/env bash
# Runs one eval case in a package copy and keeps its JSON, debug log and traces.
# Usage: run_case.sh <pkg-dir> <case> <model> <runs> <out-dir> <tag>
set -uo pipefail
pkg=$1 case=$2 model=$3 runs=$4 out=$5 tag=$6
mkdir -p "$out"
( cd "$pkg" && claude --debug-file "$out/$tag.debug.log" plugin eval . \
    --eval-dir evals/activation --case "$case" --runs "$runs" --ablation none \
    --no-publish --scaffold --trust-plugin --keep-temp --verbose \
    --model "$model" --json "$out/$tag.json" --output-dir "$out/$tag" ) \
    > "$out/$tag.stdout" 2>&1
echo "exit $? $tag"
python3 - "$out/$tag.json" "$out" "$tag" <<'PY'
import json,shutil,sys
d=json.load(open(sys.argv[1])); out,tag=sys.argv[2],sys.argv[3]
for c in d['cases']:
    for i,r in enumerate(c['arms']['with']):
        tp=r.get('tracePath')
        if tp:
            shutil.copy(tp,f"{out}/{tag}.run{i+1}.trace.jsonl")
print('cost',d.get('costUsd'))
PY
