# -*- coding: utf-8 -*-
"""第1集看守：等 5 镜视频到终态 → 逐镜 mux 声墨音轨 → 拼接第1集成片"""
import sys, json, os, time, subprocess
sys.argv = ['x']
sys.path.insert(0, r'C:\漫剧工作台\tools')
exec(open(r'C:\漫剧工作台\tools\tela_client.py', encoding='utf-8').read().split('if __name__')[0])
rpc('initialize', {'protocolVersion': '2025-03-26', 'capabilities': {}, 'clientInfo': {'name': 'wb', 'version': '1.0'}}, 1)
rpc('notifications/initialized', {}, 2)

IDS = ['01-01', '01-02', '01-03', '01-04', '01-05']
TASKS = json.load(open(r'C:\漫剧工作台\luoying_video_tasks.json', encoding='utf-8'))
FIN = r'C:\漫剧工作台\配音成片\锣影_片段'
EPFILE = r'C:\漫剧工作台\配音成片\锣影_第1集_100s.mp4'
LOG = r'C:\漫剧工作台\配音成片\_ep1_watch.log'

def log(s):
    line = time.strftime('[%H:%M:%S] ') + s
    print(line, flush=True)
    with open(LOG, 'a', encoding='utf-8') as f:
        f.write(line + '\n')

state = {}
t0 = time.time()
last_summary = 0
while True:
    all_term = True
    for sid in IDS:
        tid = TASKS[sid]
        r = tool('get_task_status', {'task_id': tid})
        st = r.get('status') if isinstance(r, dict) else 'err'
        if st not in ('done', 'failed', 'error', 'cancelled'):
            all_term = False
        if state.get(sid) != st:
            state[sid] = st
            log(f'{sid} -> {st} {(r.get("progress_text") or "")[:80] if isinstance(r, dict) else ""}')
        if st == 'failed':
            if not state.get(sid + '_err'):
                state[sid + '_err'] = r.get('error')
                log(f'{sid} FAILED: {(r.get("error") or "")[:200]}')
    el = int(time.time() - t0)
    if el // 300 != last_summary:
        last_summary = el // 300
        log(f'...{el}s ' + ' '.join(f'{s}={state.get(s,"?")}' for s in IDS))
    if all_term:
        break
    time.sleep(20)

log('ALL TERMINAL: ' + ' '.join(f'{s}={state.get(s)}' for s in IDS))
# mux done ones
done_ids = [s for s in IDS if state.get(s) == 'done']
if done_ids:
    r = subprocess.run(['python', r'C:\漫剧工作台\tools\luoying_video_run.py', 'mux', '--ids', ','.join(done_ids)],
                       capture_output=True, text=True, encoding='utf-8', errors='replace')
    log('MUX OUT:\n' + (r.stdout or '')[-2000:])
    if r.returncode != 0:
        log('MUX ERR:\n' + (r.stderr or '')[-1000:])

failed = [s for s in IDS if state.get(s) != 'done']
if failed:
    log('NOT DONE: ' + ','.join(failed))
    sys.exit(2)

# concat ep1
inputs = []
for s in IDS:
    inputs += ['-i', os.path.join(FIN, s + '.mp4')]
fc = ''.join(
    f'[{i}:v]fps=24,scale=1312:736:force_original_aspect_ratio=decrease,pad=1312:736:(ow-iw)/2:(oh-ih)/2,setsar=1,format=yuv420p[v{i}];'
    f'[{i}:a]aresample=48000,aformat=sample_rates=48000:channel_layouts=stereo[a{i}];' for i in range(len(IDS)))
fc += ''.join(f'[v{i}][a{i}]' for i in range(len(IDS))) + f'concat=n={len(IDS)}:v=1:a=1[v][a]'
cmd = ['ffmpeg', '-y', '-loglevel', 'error'] + inputs + ['-filter_complex', fc, '-map', '[v]', '-map', '[a]',
       '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-r', '24', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000',
       '-movflags', '+faststart', EPFILE]
subprocess.run(cmd, check=True)
dur = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', EPFILE],
                     capture_output=True, text=True).stdout.strip()
log(f'EP1 DONE {EPFILE} dur={dur}s')
