#!/usr/bin/env python3
"""Summarize eval traces: turn of first Skill call, first pick, Agent calls, result."""
import json,sys
for p in sys.argv[1:]:
    ev=[json.loads(l) for l in open(p)]
    turn=0; last_mid=None; first=None; first_turn=None; agents=[]; skills=[]
    for e in ev:
        if e.get('type')=='assistant' and not e.get('parent_tool_use_id'):
            mid=e['message'].get('id')
            if mid!=last_mid: turn+=1; last_mid=mid
            for c in e['message'].get('content',[]):
                if c.get('type')=='tool_use':
                    if c['name']=='Skill':
                        skills.append(c['input'].get('skill'))
                        if first is None: first=c['input'].get('skill'); first_turn=turn
                    if c['name'] in ('Agent','Task'):
                        agents.append(c['input'].get('subagent_type'))
    r=[e for e in ev if e.get('type')=='result']
    r=r[0] if r else {}
    print(f"{p.split('/')[-1]}: first={first}@turn{first_turn} skills={skills} agents={agents} result={r.get('subtype')} turns={r.get('num_turns')} cost={r.get('total_cost_usd')} ctx={[v.get('contextWindow') for v in (r.get('modelUsage') or {}).values()]}")
