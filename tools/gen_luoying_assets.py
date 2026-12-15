# -*- coding: utf-8 -*-
"""批量生成《锣影》剩余参考图：说书先生、县令、4场景、4道具"""
import sys, json, time
sys.argv = ['x']
exec(open(r'C:\漫剧工作台\tools\tela_client.py', encoding='utf-8').read().split('if __name__')[0])
rpc('initialize', {'protocolVersion':'2025-03-26','capabilities':{},'clientInfo':{'name':'wb','version':'1.0'}}, 1)
rpc('notifications/initialized', {}, 2)

STYLE = ("Art style: classic Chinese animation line drawing (老国漫勾线), mineral pigment flat coloring, silk-scroll paper texture, "
         "ink outlines of varying weight, restrained and slightly eerie, muted dark palette with muted blue/red/gold accents, "
         "film grain, 1980s Shanghai Animation Film Studio aesthetic, ghost-story illustration. ")

TAIL = " No text, no watermark, no captions, no border."

ASSETS = [
    # ---------- 角色 ----------
    ("luoying_shuoshu_turnaround",
     "Character design sheet, three-view turnaround (front view, side profile, back view) of the same middle-aged Chinese man, "
     "aligned in one horizontal row, consistent character across all three views. "
     "Storyteller, about 50 years old: grey cloth long gown, neat but plain, a wooden gavel (醒木) in one hand and a folded paper fan in the other, "
     "thin face with faint smile lines around the eyes but calm cool eyes, composed and knowing, a little sly, "
     "deliberately NOT an idealized handsome face — a working storyteller from a back-street teahouse, like a character in an 1980s old lianhuanhua. "
     "Plain neutral background, no scenery, clean sheet layout." + TAIL),

    ("luoying_xianling_turnaround",
     "Character design sheet, three-view turnaround (front view, side profile, back view) of the same Chinese county magistrate, "
     "aligned in one horizontal row, consistent character across all three views. "
     "Magistrate of a small county, about 45 years old: round face, small eyes, a mild smile like a Buddha figure, "
     "thoroughly official and mediocre, NOT sinister and NOT a villain face — a tired bureaucrat who only follows the rules, "
     "wearing an orderly dark official robe with a simple square collar and official hat, no luxury. "
     "Plain neutral background, no scenery, clean sheet layout." + TAIL),

    # ---------- 场景 ----------
    ("luoying_scene_teahouse_street",
     "Establishing wide shot of an old Chinese teahouse front hall opening onto a flagstone street, daytime. "
     "A wooden storytelling table sits at the front, rows of wooden tea tables recede into depth, a wooden window lattice and a "
     "counter with a small oil lamp at the side, worn stone doorstep, a hanging lantern outside, ancient stone-paved street beyond. "
     "Warm daylight through the windows, full hall of empty seats, quiet lived-in atmosphere, no people. " + STYLE + TAIL),

    ("luoying_scene_backroom",
     "Interior of a small back room of an old Chinese teahouse, simple and humble: a wooden bed with a thin quilt, a worn wooden table, "
     "a small oil lamp on it, a wooden stool, a small window with paper panes letting in pale daylight. "
     "Quiet, cramped, private, dim corners, no people. " + STYLE + TAIL),

    ("luoying_scene_court",
     "Interior of a traditional Chinese county court hall, medium wide shot from the hall floor toward the raised magistrate's desk: "
     "a high wooden desk on a low platform, a screen behind it, wooden rail, bare stone floor, tall windows letting soft daylight in. "
     "Solemn but not gloomy, mild and bureaucratic, empty, no people. " + STYLE + TAIL),

    ("luoying_scene_riverbank",
     "A small old river landing at night: worn stone steps descending to dark water, wooden mooring posts, a bare tree, "
     "distant faint lantern glow on the far shore, cold mist over the water. Quiet, lonely, vast. No people. " + STYLE + TAIL),

    # ---------- 道具 ----------
    ("luoying_prop_gong",
     "Prop reference photo of an old Chinese brass gong (铜锣), round with a raised boss, worn and polished in the center, "
     "a simple wooden mallet leaning beside it, hanging on a wooden frame. Centered, clean neutral background, studio prop sheet. " + STYLE + TAIL),

    ("luoying_prop_shoe",
     "Prop reference photo of a single old small Chinese cloth child's shoe, worn, faded indigo fabric, the sole worn through, "
     "a little dusty, very old. Centered, clean neutral background, studio prop sheet. " + STYLE + TAIL),

    ("luoying_prop_gavel",
     "Prop reference photo of a wooden storyteller's gavel (醒木), a small worn rectangular hardwood block, smooth corners, "
     "dark polished grain, on a clean neutral background. Centered, studio prop sheet. " + STYLE + TAIL),

    ("luoying_prop_papermoney",
     "Prop reference photo of a stack of traditional Chinese joss paper (纸钱), pale yellow rough paper money, "
     "a few loose sheets fanned out, on a clean neutral background. Centered, studio prop sheet. " + STYLE + TAIL),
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

with open(r'C:\漫剧工作台\luoying_assets_tasks.json', 'w', encoding='utf-8') as f:
    json.dump(submitted, f, ensure_ascii=False, indent=1)
print('total', len(submitted))
