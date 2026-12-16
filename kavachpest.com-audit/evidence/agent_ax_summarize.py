"""Summarize saved CDP accessibility trees; not an axe/Lighthouse audit."""
from pathlib import Path
from collections import Counter
import json

OUT=Path(__file__).parent
roles={'button','link','textbox','combobox','checkbox','radio','searchbox','spinbutton','listbox','menuitem','slider','switch'}
records=[]
for path in sorted(OUT.glob('*-ax.json')):
    tree=json.loads(path.read_text(encoding='utf-8'))
    nodes=tree.get('nodes',[])
    exposed=[n for n in nodes if not n.get('ignored',False)]
    interactive=[n for n in exposed if n.get('role',{}).get('value') in roles]
    missing=[{'nodeId':n.get('nodeId'),'backendDOMNodeId':n.get('backendDOMNodeId'),'role':n.get('role',{}).get('value')} for n in interactive if not str(n.get('name',{}).get('value','')).strip()]
    rec={'file':path.name,'nodes':len(nodes),'exposed_nodes':len(exposed),'roles':dict(Counter(n.get('role',{}).get('value') for n in exposed)),
         'interactive_count':len(interactive),'unnamed_exposed_interactive':missing,
         'form_controls':[{'role':n['role']['value'],'name':n.get('name',{}).get('value'),'backendDOMNodeId':n.get('backendDOMNodeId')} for n in interactive if n['role']['value'] not in {'button','link'}],
         'buttons':[n.get('name',{}).get('value') for n in interactive if n['role']['value']=='button']}
    records.append(rec)
output={'date':'2026-10-21','method':'CDP exposed-role/name review on saved browser trees; no axe rules or Agent-UX scoring applied','snapshots':records}
(OUT/'agent-ax-summary.json').write_text(json.dumps(output,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(output,ensure_ascii=False,indent=2))
