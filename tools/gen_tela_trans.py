import sys, json
sys.argv=['x']
exec(open(r'C:/漫剧工作台/.tmp/tela_client.py').read().split("if __name__")[0])
rpc('initialize', {'protocolVersion':'2025-03-26','capabilities':{},'clientInfo':{'name':'wb','version':'1.0'}},1)
rpc('notifications/initialized',{},2)

a = upload(r'C:/漫剧工作台/.tmp/cut4_end.png')
b = upload(r'C:/漫剧工作台/.tmp/cut5_start.png')
print('FRAME A:', json.dumps(a, ensure_ascii=False)[:200])
print('FRAME B:', json.dumps(b, ensure_ascii=False)[:200])

prompt = ("A glowing fish leaps upward out of a bright daytime fairytale cloud-and-castle reflection, "
          "breaking through the water surface; the warm golden-white clouds dissolve into rippling blue-violet "
          "night water, camera pulling back from inside the reflection to a top-down view of a dark round lake "
          "with three lily pads and a small glowing deer on one pad, two moons and a glowing tree at night. "
          "Fluid magical transition, water splash turning into light dust, smooth continuous motion, "
          "no text, no watermark, no captions.")

args = {
    'prompt': prompt,
    'submode': 'fl2va',
    'first_media_id': a['media_id'],
    'last_media_id': b['media_id'],
    'aspect': '16:9',
    'megapixels': '0.98',
    'seconds': 2,
    'checkpoint': 'auto',
    'count': 1,
    'out_name': 'v_trans_lake_cross',
    'seed': -1
}
r = tool('submit_video', args)
print('SUBMIT:', json.dumps(r, ensure_ascii=False)[:800])
