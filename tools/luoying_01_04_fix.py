# -*- coding: utf-8 -*-
"""01-04 返工看守：等 v2 完成 → 替换 → mux → 重拼第1集"""
import sys, json, os, time, subprocess, shutil
sys.argv = ['x']
sys.path.insert(0, r'C:\漫剧工作台\tools')
exec(open(r'C:\漫剧工作台\tools\tela_client.py', encoding='utf-8').read().split('if __name__')[0])
rpc('initialize', {'protocolVersion': '2025-03-26', 'capabilities': {}, 'clientInfo': {'name': 'wb', 'version': '1.0'}}, 1)
rpc('notifications/initialized', {}, 2)

TID = json.load(open(r'C:\漫剧工作台\luoying_video_0104_v2.json', encoding='utf-8'))['01-04']
TELA_OUT = r'C:\tela\Tela-H3-Studio-main\outputs\videos'
FIN = r'C:\漫剧工作台\配音成片\锣影_片段'
EPFILE = r'C:\漫剧工作台\配音成片\锣影_第1集_100s.mp4'
LOG = r'C:\漫剧工作台\配音成片\_ep1_fix.log'
IDS = ['01-01', '01-02', '01-03', '01-04', '01-05']

def log(s):
    line = time.strftime('[%H:%M:%S] ') + s
    print(line, flush=True)
    open(LOG, 'a', encoding='utf-8').write(line + '\n')

t0 = time.time(); last = -1; st = None
while True:
    r = tool('get_task_status', {'task_id': TID})
    st = r.get('status') if isinstance(r, dict) else 'err'
    el = int(time.time() - t0)
    if el // 120 != last:
        last = el // 120
        log(f'{el}s {st} {(r.get("progress_text") or "")[:90] if isinstance(r, dict) else ""}')
    if st in ('done', 'failed', 'error', 'cancelled'):
        break
    time.sleep(20)
log('TERMINAL ' + str(st))
if st != 'done':
    log('ERR ' + str(r.get('error'))[:300]); sys.exit(2)

rel = (r.get('result') or {}).get('output_rel')
log('result_rel ' + str(rel))
newp = os.path.join(TELA_OUT, rel or 'luoying_v_01_04_v2.mp4')
old = os.path.join(TELA_OUT, 'luoying_v_01_04.mp4')
if not os.path.exists(newp):
    log('MISSING ' + newp); sys.exit(3)
if os.path.exists(old):
    bkp = os.path.join(TELA_OUT, 'luoying_v_01_04_v1_bad.mp4')
    if os.path.exists(bkp):
        os.remove(bkp)
    shutil.move(old, bkp)
shutil.copy(newp, old)
log('replaced ' + old)

rr = subprocess.run(['python', r'C:\漫剧工作台\tools\luoying_video_run.py', 'mux', '--ids', '01-04'], capture_output=True, text=True, encoding='utf-8', errors='replace')
log('MUX: ' + (rr.stdout or '')[-500:] + (rr.stderr or '')[-300:])
if rr.returncode != 0:
    sys.exit(4)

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
dur = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', EPFILE], capture_output=True, text=True).stdout.strip()
log(f'EP1 REBUILT {EPFILE} dur={dur}s')
