# -*- coding: utf-8 -*-
"""生成《锣影》沈清角色造型板（老国漫勾线志怪风，清俊但反网红脸）"""
import sys, json
sys.argv = ['x']
exec(open(r'C:\漫剧工作台\tools\tela_client.py', encoding='utf-8').read().split('if __name__')[0])
rpc('initialize', {'protocolVersion':'2025-03-26','capabilities':{},'clientInfo':{'name':'wb','version':'1.0'}}, 1)
rpc('notifications/initialized', {}, 2)

PROMPT = (
    "Character design sheet, three-view turnaround (front view, side profile, back view) of the same young Chinese man, "
    "aligned in one horizontal row, consistent character across all three views. "
    "Shen Qing, about 30 years old, owner of a small teahouse: lean and slightly gaunt, square jaw (NOT a pointed V-shaped "
    "celebrity jaw), moderate straight nose, calm reserved eyes with faint dark circles under them, a tired and restrained "
    "expression, neatly tied hair with a few loose strands falling. "
    "Deliberately NOT a handsome smooth idol face — quiet, decent, a little worn down by life,像八十年代老版连环画里的清俊书生. "
    "Wearing a plain indigo-blue cotton robe with faint tea stains at the cuffs, simple cloth belt, no jewelry, "
    "sleeves slightly frayed, a clean cloth in one hand. "
    "Art style: classic Chinese animation line drawing (老国漫勾线), mineral pigment flat coloring, silk-scroll paper texture, "
    "ink outlines of varying weight, restrained and slightly melancholic, muted dark palette with indigo and pale blue accents, "
    "film grain, 1980s Shanghai Animation Film Studio aesthetic, ghost-story illustration. "
    "Plain neutral background, no scenery, no text, no watermark, no captions, no border, clean sheet layout."
)

args = {
    'prompt': PROMPT,
    'aspect': '16:9',
    'megapixels': '4mp',
    'checkpoint': 'auto',
    'submode': 'standard',
    'seed': -1,
    'count': 1,
    'out_name': 'luoying_shenqing_turnaround',
    'color_match': 'reinhard'
}
r = tool('submit_image', args)
print('SUBMIT:', json.dumps(r, ensure_ascii=False)[:1500])
