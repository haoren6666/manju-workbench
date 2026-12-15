import sys, json, time
sys.argv = ['x']
exec(open(r'C:\漫剧工作台\.tmp\tela_client.py').read().split("if __name__")[0])
rpc('initialize', {'protocolVersion':'2025-03-26','capabilities':{},'clientInfo':{'name':'wb','version':'1.0'}},1)
rpc('notifications/initialized',{},2)

BASE = r'C:\Users\<你>\WorkBuddy\spaces\2026_12_13_15-20-55'
OUT_IMG = r'C:\tela\Tela-H3-Studio-main\outputs\images'
OUT_VID = r'C:\tela\Tela-H3-Studio-main\outputs\videos'

def log(*a):
    print(*a, flush=True)

def wait(tid, max_iter=120):
    for i in range(max_iter):
        r = tool('get_task_status', {'task_id': tid})
        st = r.get('status') if isinstance(r, dict) else '?'
        if st in ('done','succeeded','success','completed'):
            return r
        if st in ('failed','error'):
            log('  !! FAILED', tid, json.dumps(r, ensure_ascii=False)[:400])
            return None
        if i % 6 == 0:
            log('  ...', st, r.get('progress_text','') if isinstance(r,dict) else '')
        time.sleep(10)
    return None

log('=== uploading references ===')
deer = upload(BASE + r'\萤_3D三视图_大图.webp')['media_id']
lake = upload(BASE + r'\星湖_3D场景全景_二次返修_大图.webp')['media_id']
door = upload(BASE + r'\星图小门_3D两状态_四次返修_大图.webp')['media_id']
log('deer:', deer, 'lake:', lake, 'door:', door)

shots = [
  {
    'id':2, 'seconds':7, 'out':'v02_deer_rise', 'refs':[deer, lake],
    'fp': ("3D fairy-tale animated film still, low ground-level camera peering through grass blades at night, "
           "a small translucent glowing baby deer with silver-white antlers bearing warm golden light orbs at the tips, "
           "pure amber eyes and slow star points inside its semi-transparent gel body, lifting its head from grass shadows, "
           "one hoof stepping forward with a ripple of cyan light on the ground, glowing grass tips, firefly particles, "
           "deep indigo-violet night, soft volumetric bloom, Pixar-style rounded 3D rendering, clean frame, "
           "no text no watermark no captions no border."),
    'vp': ("Low ground-level camera slowly tilting up as a translucent glowing baby deer lifts its head from the grass and "
           "takes its first step, warm golden orbs on its antlers brightening, a ring of cyan light rippling under its hoof, "
           "firefly particles drifting upward, gentle continuous motion, no scene cut, no text no watermark.")
  },
  {
    'id':3, 'seconds':6, 'out':'v03_meteor_up', 'refs':[deer, lake],
    'fp': ("3D fairy-tale animated film still, medium-wide tracking shot at night, a translucent glowing baby deer "
           "with silver antlers and golden orbs running toward a small round dark-blue lake across a grassy plain, "
           "a lone glowing umbrella tree passing on the left, several meteors streaking upward from the horizon into the sky "
           "as an anti-gravity wonder, glowing grass waves, deep indigo-violet night, Pixar-style rounded 3D rendering, "
           "clean frame, no text no watermark no captions no border."),
    'vp': ("Side-tracking camera moving with a translucent glowing baby deer as it runs toward a distant lake, "
           "grass waves rippling with light, several meteors rising upward from the horizon into the night sky, "
           "a glowing tree sliding past on the left, smooth continuous lateral motion, no scene cut, no text no watermark.")
  },
  {
    'id':4, 'seconds':7, 'out':'v04_lake_daytime', 'refs':[lake],
    'fp': ("3D fairy-tale animated film still, top-down aerial view of a small round lake at night, the lake surface "
           "reflecting an impossible bright daytime fairytale world within its rim: fluffy volumetric cream-white clouds, "
           "a 3D castle with spires and colonnades, schools of glowing fish swimming through the sky with warm golden light "
           "spots, volumetric god rays through cloud gaps, the bright reflection strictly contained inside the lake boundary "
           "with blue-violet night grass outside, a translucent glowing baby deer standing on the shore looking down, "
           "Pixar-style rounded 3D rendering with real depth and parallax, clean frame, no text no watermark no captions no border."),
    'vp': ("Slow top-down camera push-in toward a lake whose surface reflects a luminous daytime fairytale world of "
           "volumetric clouds, a 3D castle and glowing fish schools, god rays through clouds, the bright reflection "
           "confined strictly within the lake rim against blue-violet night outside; then a small glowing fish leaps out "
           "of the reflection breaking the water surface and dissolves into a puff of light dust, smooth continuous motion, "
           "no scene cut, no text no watermark.")
  },
  {
    'id':5, 'seconds':8, 'out':'v05_lantern_starmap', 'refs':[deer, lake],
    'fp': ("3D fairy-tale animated film still, slowly rising orbital view around a small round lake at night, "
           "leaves of a lone glowing umbrella tree detaching and becoming countless tiny floating paper lanterns rising skyward, "
           "three lily pads at the lake center blooming with star-map patterns in their hearts, a translucent glowing baby deer "
           "stepping onto one lily pad standing on water without sinking, cyan light ripples spreading into a rotating constellation, "
           "two moons above, deep indigo-violet night, Pixar-style rounded 3D rendering, clean frame, "
           "no text no watermark no captions no border."),
    'vp': ("Camera slowly orbiting and rising around a glowing tree and a round lake at night, glowing leaves lifting off "
           "as small lanterns into the sky, three lily pads blooming with constellation patterns, a translucent baby deer "
           "stepping onto a lily pad as cyan ripples spread into a rotating star map matching the galaxy above, "
           "smooth continuous orbital motion, no scene cut, no text no watermark.")
  },
  {
    'id':6, 'seconds':6, 'out':'v06_morning_door', 'refs':[door, lake],
    'fp': ("3D fairy-tale animated film still, night scene of a star lake with a small round lake at lower right and "
           "a lone glowing tree at left third, a glowing constellation converging over the lake center into a one-person-height "
           "luminous small door, warm orange morning light glowing through the door crack, a tiny brighter light point "
           "reaching out from inside the door, two moons, deep indigo-violet night with soft volumetric mist, "
           "Pixar-style rounded 3D rendering, clean frame, no text no watermark no captions no border."),
    'vp': ("Slow camera pull-back then push-in toward a lake at night as a glowing star map converges over the water "
           "into a single luminous door, warm orange morning light spilling from the crack, a tiny curious light point "
           "reaching out toward the camera, the frame fading toward black at the very end, smooth continuous motion, "
           "no scene cut, no text no watermark.")
  },
]

manifest = []
for s in shots:
    sid = s['id']
    log(f'===== SHOT {sid} frame =====')
    fr = tool('submit_image', {
        'prompt': s['fp'], 'ref_media_ids': s['refs'], 'aspect':'16:9', 'megapixels':'4mp',
        'checkpoint':'auto', 'submode':'standard', 'count':1, 'out_name':f'shot{sid}_frame',
        'color_match':'reinhard', 'seed':-1
    })
    if not fr.get('task_ids'):
        log('  submit_image failed', fr); continue
    ftid = fr['task_ids'][0]
    log('  frame task', ftid)
    fres = wait(ftid)
    if not fres:
        continue
    fname = fres['result']['output_rel']
    log('  frame done', fname)
    fmid = upload(OUT_IMG + '\\' + fname)['media_id']
    log('  frame media', fmid)

    log(f'===== SHOT {sid} video =====')
    vr = tool('submit_video', {
        'prompt': s['vp'], 'submode':'single', 'single_media_id': fmid, 'aspect':'16:9',
        'megapixels':'0.98', 'seconds': s['seconds'], 'checkpoint':'auto', 'count':1,
        'out_name': s['out'], 'seed':-1
    })
    if not vr.get('task_ids'):
        log('  submit_video failed', vr); continue
    vtid = vr['task_ids'][0]
    log('  video task', vtid)
    vres = wait(vtid)
    if not vres:
        continue
    vname = vres['result']['output_rel']
    log('  video done', vname)
    manifest.append({'shot': sid, 'frame': fname, 'video': vname,
                     'video_path': OUT_VID + '\\' + vname, 'seconds': s['seconds'],
                     'ftid': ftid, 'vtid': vtid})

with open(r'C:\漫剧工作台\.tmp\manifest.json','w',encoding='utf-8') as f:
    json.dump(manifest, f, ensure_ascii=False, indent=2)
log('=== ALL DONE ===', json.dumps(manifest, ensure_ascii=False))
