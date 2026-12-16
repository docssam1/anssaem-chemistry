from pathlib import Path
import json
base=Path(__file__).resolve().parent
data={key:json.loads((base/'data'/(key+'.json')).read_text(encoding='utf8')) for key in ['labs', 'lessons', 'words', 'samples', 'papers', 'items', 'domains', 'terms', 'motion', 'awards', 'boards', 'boardIds', 'voices', 'focus', 'drills', 'pairs']}
assert set(data['pairs'].values())<=data['drills'].keys()
assert set(data['boardIds'].values())<=data['boards'].keys()
assert all(len(q[1])==4 and 0<=q[2]<4 and len(q[3])==3 for q in data['drills'].values())
template=(base/'src/template.html').read_text(encoding='utf8')
assert template.count('__DATA__')==1
payload=json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
(base/'index.html').write_text(template.replace('__DATA__',payload),encoding='utf8')
