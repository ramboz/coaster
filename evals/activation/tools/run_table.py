#!/usr/bin/env python3
"""Write slice 004-01's per-run table (AC 5) as Markdown. Usage: run_table.py <counted-dir> <out.md>"""
import json,sys,os,collections
sys.path.insert(0,os.path.dirname(__file__))
O,out=sys.argv[1],sys.argv[2]
EXPECTED={'01':'capture','02':'scout','03':'scout','04':'frame','05':'challenge','06':'challenge','07':'name','08':'handoff','09':None,'10':None}
def short(s): return s.replace('coaster:','') if s else s
lines=[]
for m,lab in (('sonnet-5-5','Sonnet'),('opus-5-5','Opus')):
    j=json.load(open(f'{O}/{m}.json'))
    cls={r['file']:r for r in json.load(open(f"{O}/{m.split('-')[0]}-classes.json"))}
    lines+=[f'## {lab} (`claude-{m}`)','',
            '| Run | First pick, at turn | Class | Later `Skill` calls | `Agent` calls | Turns | Ended | Cost (USD) |',
            '|---|---|---|---|---|---|---|---|']
    for c in j['cases']:
        for i,r in enumerate(c['arms']['with']):
            f=f"{c['name']}.run{i+1}.trace.jsonl"; x=cls[f]
            ev=[json.loads(l) for l in open(f'{O}/{m}-traces/{f}')]
            ids=[]
            for e in ev:
                if e.get('type')=='assistant' and not e.get('parent_tool_use_id'):
                    mid=e['message'].get('id')
                    if not ids or ids[-1]!=mid: ids.append(mid)
            fp=f"`{x['first']}`, {x['first_turn']}" if x['first'] else 'none'
            later=', '.join(f'`{s}`' for s in x['skills'][1:]) or 'none'
            ag=collections.Counter((a,top) for a,top in x['agents'])
            agents=', '.join(f"`{a}`{'' if top else ' (from a subagent)'}"+(f' ×{n}' if n>1 else '') for (a,top),n in ag.items()) or 'none'
            ended='done' if x['end']=='success' else ('turn limit' if x['end']=='error_max_turns' else x['end'])
            lines.append(f"| {c['name']} #{i+1} | {fp} | {x['cls']} | {later} | {agents} | {len(ids)} | {ended} | {r['costUsd']:.3f} |")
    lines.append('')
open(out,'w').write('\n'.join(lines))
print('rows',sum(1 for l in lines if l.startswith('| 0') or l.startswith('| 1')))
