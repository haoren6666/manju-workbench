import sys, json
sys.argv=['x']
exec(open(r'C:/漫剧工作台/.tmp/tela_client.py').read().split("if __name__")[0])
rpc('initialize', {'protocolVersion':'2025-03-26','capabilities':{},'clientInfo':{'name':'wb','version':'1.0'}},1)
rpc('notifications/initialized',{},2)

frame = r'C:/tela/Tela-H3-Studio-main/outputs/images/shot1_star_lake_frame.png'
up = upload(frame)
print('UPLOAD FRAME:', json.dumps(up, ensure_ascii=False)[:300])
mid = up['media_id']

PROMPT = ("Slow cinematic camera push-in on a 3D fairy-tale night grassland. A lone glowing tree at left third, "
          "a small round dark-blue mirror lake at lower right, two moons at upper left, three rounded hills on the horizon. "
          "A gentle wind sweeps across the plain and the grass tips light up one after another with tiny cyan-green glows, "
          "like a string of lanterns being lit from foreground to distant hills, with soft floating dust motes and gentle bloom. "
          "Subtle motion only, continuous stable shot, no scene cut, no text, no watermark, no captions.")

args = {
    'prompt': PROMPT,
    'submode': 'single',
    'single_media_id': mid,
    'aspect': '16:9',
    'megapixels': '0.98',
    'seconds': 6,
    'checkpoint': 'auto',
    'seed': -1,
    'count': 1,
    'out_name': 'v01_star_lake_grasslight'
}
r = tool('submit_video', args)
print('SUBMIT VIDEO:', json.dumps(r, ensure_ascii=False)[:800])
