# -*- coding: utf-8 -*-
"""返工5张《锣影》参考图：说书先生、县令、醒木、纸钱、茶铺门头"""
import sys, json, time
sys.argv = ['x']
exec(open(r'C:\漫剧工作台\tools\tela_client.py', encoding='utf-8').read().split('if __name__')[0])
rpc('initialize', {'protocolVersion':'2025-03-26','capabilities':{},'clientInfo':{'name':'wb','version':'1.0'}}, 1)
rpc('notifications/initialized', {}, 2)

STYLE = ("Art style: classic Chinese animation line drawing (老国漫勾线), mineral pigment flat coloring, silk-scroll paper texture, "
         "ink outlines of varying weight, restrained and slightly eerie, muted dark palette, film grain, "
         "1980s Shanghai Animation Film Studio aesthetic, old Liaozhai illustration. ")
TAIL = " No text, no watermark, no captions, no border, no letters, no characters."

ASSETS = [
    ("luoying_shuoshu_turnaround_v2",
     "Character design sheet, three-view turnaround (front view, side profile, back view) of the same middle-aged Chinese man, "
     "aligned in one horizontal row, consistent character across all three views. "
     "Storyteller, about 50 years old: grey cloth long gown, neat but plain; a small rectangular wooden block (a storyteller's "
     "gavel) in one hand and a folded paper fan in the other. Thin face with faint smile lines around the eyes but calm cool eyes, "
     "composed and knowing, a little sly; NOT an idealized handsome face — a back-street teahouse storyteller. "
     "Plain neutral parchment background, no scenery, clean sheet layout, darker muted lighting with paper grain. " + STYLE + TAIL),

    ("luoying_xianling_turnaround_v2",
     "Character design sheet, three-view turnaround (front view, side profile, back view) of the same Chinese county magistrate, "
     "aligned in one horizontal row, consistent character across all three views. "
     "Magistrate of a small county, about 45 years old: round face, small eyes, mild smile like a Buddha figure, thoroughly "
     "official and mediocre, NOT sinister and NOT a villain face — a tired bureaucrat who only follows the rules; "
     "orderly dark official robe with simple square collar and official hat, no luxury. "
     "Plain neutral parchment background, no scenery, clean sheet layout, darker muted lighting with paper grain. " + STYLE + TAIL),

    ("luoying_prop_gavel_v2",
     "Prop reference of a storyteller's gavel (醒木): a single small plain rectangular block of dark worn hardwood, palm-sized, "
     "flat top, NO handle, NO carving, NO ornament, NO writing. Resting on a plain sheep-wool grey paper background. "
     "Centered, studio prop sheet, soft even light. " + STYLE + TAIL),

    ("luoying_prop_papermoney_v2",
     "Prop reference of traditional Chinese joss paper (纸钱): a neat stack of rough pale-yellow paper sheets, a few loose sheets "
     "fanned out beside it, each sheet with a square hole punched in the middle. Completely plain paper — NO printed characters, "
     "NO faces, NO patterns, NO text. On a plain light grey paper background. Centered, studio prop sheet, soft even light. " + STYLE + TAIL),

    ("luoying_scene_teahouse_street_v2",
     "Establishing wide shot of an old Chinese teahouse front hall opening onto a flagstone street, daytime. "
     "A wooden storytelling table sits at the front, rows of wooden tea tables recede into depth, a wooden window lattice and a "
     "counter with a small oil lamp at the side, worn stone doorstep, a hanging lantern outside, ancient stone-paved street beyond. "
     "The wooden signboard above the entrance is completely BLANK — no characters, no writing anywhere on walls, signs or "
     "lanterns. Warm daylight through the windows, empty hall, quiet lived-in atmosphere, no people. " + STYLE + TAIL),
]

submitted = []
for name, prompt in ASSETS:
    r = tool('submit_image', {
        'prompt': prompt,
        'aspect': '16:9',
        'megapixels': '4mp',
        'checkpoint': 'auto',
        'submode': 'standard',
        'seed': -1,
        'count': 1,
        'out_name': name,
        'color_match': 'reinhard'
    })
    tid = (r.get('task_ids') or [None])[0] if isinstance(r, dict) else None
    submitted.append({'name': name, 'task_id': tid, 'ok': bool(isinstance(r, dict) and r.get('ok'))})
    print('SUBMIT', name, '->', tid, flush=True)

json.dump(submitted, open(r'C:\漫剧工作台\luoying_fix_tasks.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('total', len(submitted))
