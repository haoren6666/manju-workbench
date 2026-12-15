# -*- coding: utf-8 -*-
"""声墨 Shengmo MCP HTTP 直连客户端（127.0.0.1:11456）"""
import json, urllib.request

URL = 'http://127.0.0.1:11456/mcp'
_id = 0

def rpc(method, params=None):
    global _id
    _id += 1
    body = {'jsonrpc': '2.0', 'id': _id, 'method': method}
    if params is not None:
        body['params'] = params
    req = urllib.request.Request(URL, data=json.dumps(body, ensure_ascii=False).encode('utf-8'),
                                 headers={'Content-Type': 'application/json'}, method='POST')
    with urllib.request.urlopen(req, timeout=120) as r:
        raw = r.read().decode('utf-8')
    return json.loads(raw)

def call(name, arguments=None):
    r = rpc('tools/call', {'name': name, 'arguments': arguments or {}})
    res = r.get('result') or {}
    c = res.get('content', [])
    txt = '\n'.join(x.get('text', '') for x in c if x.get('type') == 'text')
    try:
        return json.loads(txt)
    except Exception:
        return txt
