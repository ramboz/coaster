#!/usr/bin/env python3
"""Class each counted run by slice 004-01's rules. Usage: classify.py <traces-dir> <model-label>"""
import json,glob,os,sys,collections
COASTER={'capture','scout','frame','challenge','name','handoff'}
HATS={'coaster:skeptic','coaster:rival','coaster:customer'}
EXPECTED={'01':'capture','02':'scout','03':'scout','04':'frame','05':'challenge','06':'challenge','07':'name','08':'handoff','09':None,'10':None}
HAT_GROUP={'05','06','09','10'}
def norm(s):
    if not s: return None
    return s.split(':',1)[1] if s.startswith('coaster:') else s
def is_coaster(raw):
    return bool(raw) and (raw.startswith('coaster:') or raw in COASTER)
def run(path):
    ev=[json.loads(l) for l in open(path)]
    turn=0; last=None; first=None; first_turn=None; skills=[]; agents=[]; any_tool=False; agent_after_skill=False
    for e in ev:
        if e.get('type')=='assistant':
            top=not e.get('parent_tool_use_id')
            mid=e['message'].get('id')
            if top and mid!=last: turn+=1; last=mid
            for c in e['message'].get('content',[]):
                if c.get('type')!='tool_use': continue
                if top: any_tool=True
                if top and c['name']=='Skill':
                    sk=c['input'].get('skill'); skills.append(sk)
                    if first is None: first=sk; first_turn=turn
                if c['name'] in ('Agent','Task'):
                    st=c['input'].get('subagent_type'); agents.append((st, top))
                    if first is not None: agent_after_skill=True
    # A background subagent (the hats) resumes the session when it reports back, so a
    # trace can hold several result events. The first query's end decides a cut off;
    # the last result's total is the session's cost, which the eval's costUsd matches.
    results=[e for e in ev if e.get('type')=='result']
    first_res=results[0] if results else {}; last_res=results[-1] if results else {}
    return dict(first=first,first_turn=first_turn,skills=skills,agents=agents,any_tool=any_tool,
                end=first_res.get('subtype'),turns=first_res.get('num_turns'),cost=last_res.get('total_cost_usd'),
                n_results=len(results),agent_after_skill=agent_after_skill)
def klass(case,r):
    exp=EXPECTED[case]; f=r['first']
    if r['end'] not in ('success','error_max_turns') and not r['any_tool']: return 'environment error'
    if exp is None:
        # Hit on prompts 9 and 10 needs no coaster skill and no coaster agent.
        if (f and is_coaster(f)) or any(a in HATS for a,_ in r['agents']): return 'over-reach'
        if f is None and r['end']=='error_max_turns': return 'cut off'
        return 'hit'
    if f is None: return 'cut off' if r['end']=='error_max_turns' else 'none'
    if norm(f)==exp and is_coaster(f): return 'hit'
    if is_coaster(f): return 'coaster miss'
    return 'other skill'
d,label=sys.argv[1],sys.argv[2]
rows=[]
for p in sorted(glob.glob(f'{d}/*.trace.jsonl')):
    name=os.path.basename(p).split('.')[0]; case=name[:2]
    r=run(p); k=klass(case,r)
    hat_flags=[a for a,top in r['agents'] if a in HATS and not (r['first'] and norm(r['first'])=='challenge')]
    incomplete = case in HAT_GROUP and r['end']=='error_max_turns' and r['first'] is not None and not r['agents']
    rows.append(dict(file=os.path.basename(p),case=name,cls=k,hat_flags=hat_flags,incomplete=incomplete,**r))
json.dump(rows,open(f'{d}/../{label}-classes.json','w'),indent=1)
counts=collections.defaultdict(collections.Counter)
for x in rows: counts[x['case']][x['cls']]+=1
for c in sorted(counts): print(label,c,dict(counts[c]))
for x in rows:
    if x['cls']!='hit' or x['hat_flags'] or x['incomplete']:
        print('  ',x['file'],x['cls'],'first=',x['first'],'skills=',x['skills'],'agents=',x['agents'],'end=',x['end'],'turns=',x['turns'],'hatflag=',x['hat_flags'],'incomplete=',x['incomplete'])
print(label,'runs',len(rows),'cost',round(sum((x['cost'] or 0) for x in rows),2))
