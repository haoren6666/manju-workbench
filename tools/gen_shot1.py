import sys, json, time
sys.argv=['x']
exec(open(r'C:/漫剧工作台/tools/tela_client.py').read().split("if __name__")[0])
rpc('initialize', {'protocolVersion':'2025-03-26','capabilities':{},'clientInfo':{'name':'wb','version':'1.0'}}, 1)
rpc('notifications/initialized', {}, 2)

PROMPT = ("3D fairy-tale animated film still, wide establishing shot of a starlit grassland at night. "
          "Deep indigo-violet night sky with two moons (one large pale moon, one smaller cool-cyan moon) at upper left, "
          "a low horizontal band of purple galactic dust near the horizon. A lone umbrella-canopied tree at left third "
          "with faintly glowing translucent leaves, a small round dark-blue mirror lake at lower right with three lily pads, "
          "three low rounded hills on the far horizon, flat grassland. Grass tips beginning to glow with tiny cyan-green "
          "light points. Soft volumetric light, gentle bloom, floating dust motes, cinematic depth of field, "
          "Pixar-style rounded 3D rendering, clean image, no text, no watermark, no captions, no border.")

args = {
    'prompt': PROMPT,
    'ref_media_ids': ['upload:mcp_1214_102723_3b2a71.webp'],
    'aspect': '16:9',
    'megapixels': '4mp',
    'checkpoint': 'auto',
    'submode': 'standard',
    'seed': -1,
    'count': 1,
    'out_name': 'shot1_star_lake_frame',
    'color_match': 'reinhard'
}
r = tool('submit_image', args)
print('SUBMIT:', json.dumps(r, ensure_ascii=False)[:1200])
