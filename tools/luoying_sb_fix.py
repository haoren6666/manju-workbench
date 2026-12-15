# -*- coding: utf-8 -*-
"""《锣影》4 镜返工：04-02 04-03 06-02 06-05"""
import sys, json, time, os
ARGS = list(sys.argv[1:])
sys.path.insert(0, r'C:\漫剧工作台\tools')
sys.argv = ['x']
exec(open(r'C:\漫剧工作台\tools\tela_client.py', encoding='utf-8').read().split('if __name__')[0])
rpc('initialize', {'protocolVersion':'2025-03-26','capabilities':{},'clientInfo':{'name':'wb','version':'1.0'}}, 1)
rpc('notifications/initialized', {}, 2)
from luoying_shots import STYLE, TAIL

MEDIA = json.load(open(r'C:\漫剧工作台\luoying_tela_media.json', encoding='utf-8'))
TASKS = r'C:\漫剧工作台\luoying_sb_fix_tasks.json'

FIX = [
    ("04-02", "Two-shot wide at the teahouse counter corner, dramatic action moment: Shen Qing (lean young man in indigo-blue robe) has just SHOVED Zhou Po (old woman with grey bun, gold hairpins, dark crimson padded jacket) hard on the shoulder; she is staggering backwards, off-balance, about to hit the sharp wooden counter corner behind her; the brass gong knocked to the floor; daylight; the gesture clearly reads as a violent shove, not a gentle pat.", ["zhoupo", "shenqing", "teahouse", "gong"]),
    ("04-03", "Medium close on Shen Qing in indigo-blue robe frozen in place after pushing, staring down at his own hand; behind him on the floor by the wooden counter corner lies Zhou Po, an OLD WOMAN wearing a dark CRIMSON RED padded jacket and grey bun with gold hairpins, motionless, holding a cloth shoe; daylight; the person on the floor is clearly wearing red, not blue.", ["shenqing", "zhoupo", "teahouse"]),
    ("06-02", "Medium shot in a Chinese county court hall with EXACTLY four people: Shen Qing in indigo-blue robe KNEELING in the centre speaking urgently; the storyteller in grey gown standing at left testifying; Zhou Po, an old woman in dark crimson padded jacket with grey bun, gold pins and a white bandage wrapped around her head, STANDING quietly at right holding an old cloth shoe; the round-faced magistrate in dark robe and official hat seated behind the raised desk in the background; soft daylight; only one person wears blue.", ["shenqing", "storyteller", "zhoupo", "xianling", "court"]),
    ("06-05", "Medium wide shot in the county court hall with EXACTLY three people: the round-faced magistrate in dark official robe and black official hat sits behind the raised desk pronouncing judgment; Shen Qing, a lean young man in indigo-blue robe, KNEELS on the stone floor in front of the desk; Zhou Po, an old woman in dark crimson padded jacket, grey bun, gold pins and a white bandage wrapped around her head, STANDS beside him holding the old cloth shoe; soft daylight; no extra officials or clerks.", ["xianling", "shenqing", "zhoupo", "court"]),
]

if (ARGS[0] if ARGS else '') == 'submit':
    tasks = json.load(open(TASKS, encoding='utf-8')) if os.path.exists(TASKS) else {}
    for sid, prompt, refs in FIX:
        r = tool('submit_image', {
            'prompt': prompt + ' ' + STYLE + TAIL,
            'ref_media_ids': [MEDIA[k] for k in refs],
            'aspect': '16:9', 'megapixels': '4mp', 'checkpoint': 'auto', 'submode': 'standard',
            'seed': -1, 'count': 1,
            'out_name': 'luoying_sb_' + sid.replace('-', '_') + '_v2',
            'color_match': 'reinhard',
        })
        tid = (r.get('task_ids') or [None])[0] if isinstance(r, dict) else None
        tasks[sid] = tid
        print('SUBMIT', sid, tid, flush=True)
    json.dump(tasks, open(TASKS, 'w', encoding='utf-8'), ensure_ascii=False)
elif (ARGS[0] if ARGS else '') == 'poll':
    tasks = json.load(open(TASKS, encoding='utf-8'))
    pending = dict(tasks)
    for i in range(60):
        for sid, tid in list(pending.items()):
            r = tool('get_task_status', {'task_id': tid})
            st = r.get('status') if isinstance(r, dict) else '?'
            if st in ('done', 'failed', 'error'):
                print(f'[{i*10}s] {sid} -> {st}', flush=True)
                del pending[sid]
        if not pending:
            break
        time.sleep(10)
    print('LEFT', pending)
