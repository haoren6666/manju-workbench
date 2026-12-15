import sys, json, time
sys.argv=['x']
exec(open(r'C:/漫剧工作台/.tmp/tela_client.py').read().split("if __name__")[0])
rpc('initialize', {'protocolVersion':'2025-03-26','capabilities':{},'clientInfo':{'name':'wb','version':'1.0'}}, 1)
rpc('notifications/initialized', {}, 2)
tid = sys.argv[1] if len(sys.argv)>1 else '20261214_102730_278814'
for i in range(40):
    r = tool('get_task_status', {'task_id': tid})
    s = json.dumps(r, ensure_ascii=False)
    print(f'[{i*5}s]', s[:500])
    if isinstance(r, dict) and r.get('status') in ('succeeded','success','completed','done','failed','error'):
        break
    time.sleep(5)
