# -*- coding: utf-8 -*-
"""《锣影》分镜画面 Tela 批量生成：提交 + 轮询"""
import sys, json, time, os
ARGS = list(sys.argv[1:])
sys.path.insert(0, r'C:\漫剧工作台\tools')
sys.argv = ['x']
exec(open(r'C:\漫剧工作台\tools\tela_client.py', encoding='utf-8').read().split('if __name__')[0])
rpc('initialize', {'protocolVersion':'2025-03-26','capabilities':{},'clientInfo':{'name':'wb','version':'1.0'}}, 1)
rpc('notifications/initialized', {}, 2)

from luoying_shots import SHOTS, full_prompt

MEDIA = json.load(open(r'C:\漫剧工作台\luoying_tela_media.json', encoding='utf-8'))
TASKS_PATH = r'C:\漫剧工作台\luoying_sb_tasks.json'

def load_tasks():
    if os.path.exists(TASKS_PATH):
        return json.load(open(TASKS_PATH, encoding='utf-8'))
    return {}

def save_tasks(d):
    json.dump(d, open(TASKS_PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

cmd = ARGS[0] if len(ARGS) > 0 else 'help'
# args after --ids
ids = None
if '--ids' in ARGS:
    ids = ARGS[ARGS.index('--ids') + 1].split(',')

if cmd == 'submit':
    tasks = load_tasks()
    for sid, prompt, refs in SHOTS:
        if ids and sid not in ids:
            continue
        if sid in tasks and tasks[sid].get('task_id'):
            print('skip', sid, tasks[sid]['task_id'], flush=True)
            continue
        r = tool('submit_image', {
            'prompt': full_prompt(prompt),
            'ref_media_ids': [MEDIA[k] for k in refs if k in MEDIA],
            'aspect': '16:9',
            'megapixels': '4mp',
            'checkpoint': 'auto',
            'submode': 'standard',
            'seed': -1,
            'count': 1,
            'out_name': 'luoying_sb_' + sid.replace('-', '_'),
            'color_match': 'reinhard',
        })
        tid = (r.get('task_ids') or [None])[0] if isinstance(r, dict) else None
        tasks[sid] = {'task_id': tid, 'refs': refs, 'ok': bool(isinstance(r, dict) and r.get('ok'))}
        print('SUBMIT', sid, tid, flush=True)
        save_tasks(tasks)

elif cmd == 'poll':
    tasks = load_tasks()
    pending = {sid: t['task_id'] for sid, t in tasks.items() if ids is None or sid in ids}
    done = {}
    for i in range(180):
        for sid, tid in list(pending.items()):
            r = tool('get_task_status', {'task_id': tid})
            st = r.get('status') if isinstance(r, dict) else '?'
            if st in ('done', 'failed', 'error'):
                done[sid] = st
                print(f'[{i*10}s] {sid} -> {st}', flush=True)
                tasks[sid]['status'] = st
                tasks[sid]['result'] = r.get('result') if isinstance(r, dict) else None
                save_tasks(tasks)
                del pending[sid]
        if not pending:
            break
        time.sleep(10)
    print('DONE', len(done), 'LEFT', pending)

elif cmd == 'reset':
    if os.path.exists(TASKS_PATH):
        os.remove(TASKS_PATH)
    print('reset')
