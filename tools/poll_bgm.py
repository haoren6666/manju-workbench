import json, urllib.request, time
BASE='http://127.0.0.1:8791'
JID='9f40a04b492582b9'
def get(p):
    with urllib.request.urlopen(BASE+p, timeout=15) as r: return json.loads(r.read().decode())
for i in range(120):
    d=get(f'/v1/music/jobs/{JID}')
    st=d.get('status'); ph=d.get('phase')
    print(f'[{i*10}s] status={st} phase={ph} msg={str(d.get("message",""))[:80]}', flush=True)
    if st in ('completed','failed','cancelled','done','succeeded'):
        print('FINAL:', json.dumps(d, ensure_ascii=False)[:2000], flush=True)
        break
    time.sleep(10)
