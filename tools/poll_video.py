import sys, json, time
sys.argv=['x']
exec(open(r'C:/漫剧工作台/.tmp/tela_client.py').read().split("if __name__")[0])
rpc('initialize', {'protocolVersion':'2025-03-26','capabilities':{},'clientInfo':{'name':'wb','version':'1.0'}},1)
rpc('notifications/initialized',{},2)
tid = '20261214_102839_002399'
for i in range(60):
    r = tool('get_task_status', {'task_id': tid})
    if isinstance(r, dict):
        st = r.get('status')
        prog = r.get('progress_text','')
        print(f'[{i*10}s] status={st} {prog}')
        if st in ('done','succeeded','success','completed','failed','error'):
            print(json.dumps(r, ensure_ascii=False)[:1500]); break
    time.sleep(10)
