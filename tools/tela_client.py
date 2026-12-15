import json, os, base64, urllib.request

CONF = json.load(open(os.path.expanduser('~/.workbuddy/mcp.json'), encoding='utf-8'))['mcpServers']['tela-studio']
URL = CONF['url']
HDR = {'Content-Type': 'application/json', 'Accept': 'application/json, text/event-stream'}
HDR.update(CONF.get('headers', {}))
_session = None

def rpc(method, params=None, id=1):
    global _session
    body = {'jsonrpc': '2.0', 'method': method, 'id': id}
    if params is not None: body['params'] = params
    h = dict(HDR)
    if _session: h['Mcp-Session-Id'] = _session
    req = urllib.request.Request(URL, data=json.dumps(body).encode(), headers=h, method='POST')
    with urllib.request.urlopen(req, timeout=60) as r:
        sid = r.headers.get('Mcp-Session-Id')
        if sid and not _session: _session = sid
        raw = r.read().decode()
    if raw.lstrip().startswith('{'):
        return json.loads(raw)
    out = None
    for line in raw.splitlines():
        if line.startswith('data:'):
            d = line[5:].strip()
            if d and d != '[DONE]':
                out = json.loads(d)
    return out

def tool(name, args):
    r = rpc('tools/call', {'name': name, 'arguments': args}, 99)
    if not r or 'result' not in r: return r
    c = r['result'].get('content', [])
    txt = '\n'.join(x.get('text','') for x in c if x.get('type')=='text')
    try: return json.loads(txt)
    except: return txt

def upload(path):
    return tool('upload_media', {'filename': os.path.basename(path), 'content_base64': base64.b64encode(open(path,'rb').read()).decode()})

if __name__ == '__main__':
    print('INIT:', json.dumps(rpc('initialize', {'protocolVersion':'2025-03-26','capabilities':{},'clientInfo':{'name':'wb','version':'1.0'}}, 1), ensure_ascii=False)[:200])
    rpc('notifications/initialized', {}, 2)
    up = upload(r'C:/Users/<你>/WorkBuddy/spaces/2026_12_13_15-20-55/星湖_3D场景全景_二次返修_大图.webp')
    print('UPLOAD:', json.dumps(up, ensure_ascii=False)[:800])
