import json, urllib.request, random, time

BASE = 'http://127.0.0.1:8791'

def post(path, data):
    req = urllib.request.Request(BASE+path, data=json.dumps(data).encode(),
        headers={'Content-Type':'application/json'}, method='POST')
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode())

def get(path):
    with urllib.request.urlopen(BASE+path, timeout=30) as r:
        return json.loads(r.read().decode())

style = ("Instrumental only, no vocals, no lyrics: ethereal dreamy fairy-tale film score. "
         "A delicate solo felt piano theme as the main melody, gentle harp arpeggios flowing underneath, "
         "a soft warm string pad swelling in the background, slow and spacious around 66 BPM. "
         "Three gradual gentle crescendos like waves of starlight, luminous and magical night atmosphere, "
         "deep indigo blue mood with warm golden sparks, no drums, no percussion, no electronic beats, "
         "spacious reverb, cinematic, calm and wondrous.")

# 复用 melody 模板的完整参数骨架，只改 style/duration/seed，去掉 abc 让模型自由生成
gs = json.load(open(r'C:/漫剧工作台/.tmp/yue_songs.json', encoding='utf-8'))
tpl = [x for x in gs if x['title']=='BGM ABC part1'][0]['generation_settings']

payload = {
    'style': style,
    'lyrics': '',
    'cot': 'melody',
    'duration': 45.0,
    'seed': random.randint(1, 2**31-1),
    'lm_seed': random.randint(1, 2**31-1),
    'steps': 32,
    'output_format': 'flac',
    'client_ref': f'yexinghu_bgm_{int(time.time())}',
}
# 保留模板的采样/求解器等高级参数
for k in ['companion_scale','abc_sampling','semantic_sampling','solver','cfg_scale','peak_clip']:
    if k in tpl: payload[k] = tpl[k]

print('PAYLOAD:', json.dumps(payload, ensure_ascii=False)[:600])
r = post('/v1/music/jobs', payload)
print('SUBMIT:', json.dumps(r, ensure_ascii=False)[:1000])
