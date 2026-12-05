#!/usr/bin/env bash
# Runs the whole activation suite on one model and keeps every run's trace.
# Usage: run_suite.sh <pkg-dir> <model> <runs> <max-cost-usd> <out-dir> <tag>
set -uo pipefail
pkg=$1 model=$2 runs=$3 ceiling=$4 out=$5 tag=$6
mkdir -p "$out"
( cd "$pkg" && claude --debug-file "$out/$tag.debug.log" plugin eval . \
    --eval-dir evals/activation --runs "$runs" --ablation none -j 4 \
    --max-cost-usd "$ceiling" --threshold 0 \
    --no-publish --scaffold --trust-plugin --keep-temp --verbose \
    --model "$model" --json "$out/$tag.json" --output-dir "$out/$tag" ) \
    > "$out/$tag.stdout" 2>&1
echo "exit $? $tag"
python3 - "$out/$tag.json" "$out" "$tag" <<'PY'
import json,shutil,sys,os
d=json.load(open(sys.argv[1])); out,tag=sys.argv[2],sys.argv[3]
os.makedirs(f"{out}/{tag}-traces",exist_ok=True)
n=0
for c in d['cases']:
    for i,r in enumerate(c['arms']['with']):
        tp=r.get('tracePath')
        if tp and os.path.exists(tp):
            shutil.copy(tp,f"{out}/{tag}-traces/{c['name']}.run{i+1}.trace.jsonl"); n+=1
print('traces',n,'cost',d.get('costUsd'),'partial',d.get('partial'))
PY
