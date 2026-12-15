# -*- coding: utf-8 -*-
"""生成《锣影》周婆角色造型板（老国漫勾线志怪风，反网红脸）"""
import sys, json
sys.argv = ['x']
exec(open(r'C:\漫剧工作台\tools\tela_client.py', encoding='utf-8').read().split('if __name__')[0])
rpc('initialize', {'protocolVersion':'2025-03-26','capabilities':{},'clientInfo':{'name':'wb','version':'1.0'}}, 1)
rpc('notifications/initialized', {}, 2)

PROMPT = (
    "Character design sheet, three-view turnaround (front view, side profile, back view) of the same elderly Chinese woman, "
    "aligned in one horizontal row, consistent character across all three views. "
    "Zhou Po, about 60 years old: high prominent cheekbones, sharp upturned slanted eyebrows, narrow long eyes with slightly "
    "pale cloudy whites, deep nasolabial folds, downturned mouth corners, weathered rough skin, thin lips. "
    "Deliberately NOT a beautiful or smooth idealized face — angular, odd, memorable,像从八十年代老版《聊斋》线描稿里走出来的人物. "
    "Wearing a dark crimson red cotton padded jacket, a full set of ornate gold hairpins in a bundled grey bun, "
    "sleeves frayed at the cuffs, holding an old small cloth shoe in one hand. "
    "Art style: classic Chinese animation line drawing (老国漫勾线), mineral pigment flat coloring, silk-scroll paper texture, "
    "ink outlines of varying weight, restrained and slightly eerie, muted dark palette with crimson and dull gold accents, "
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
    'out_name': 'luoying_zhoupo_turnaround',
    'color_match': 'reinhard'
}
r = tool('submit_image', args)
print('SUBMIT:', json.dumps(r, ensure_ascii=False)[:1500])
