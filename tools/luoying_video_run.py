# -*- coding: utf-8 -*-
"""《锣影》视频生成流水线：submit / poll / mux（声画同出）"""
import sys, json, os, time, wave, subprocess
ARGS = list(sys.argv[1:])
sys.argv = ['x']
sys.path.insert(0, r'C:\漫剧工作台\tools')
exec(open(r'C:\漫剧工作台\tools\tela_client.py', encoding='utf-8').read().split('if __name__')[0])
from luoying_video_prompts import video_prompt, SECONDS, ALL_IDS
from luoying_video_official import OFFICIAL
from luoying_voice_full import LINES

TASKS = r'C:\漫剧工作台\luoying_video_tasks.json'
TELA_OUT = r'C:\tela\Tela-H3-Studio-main\outputs\videos'
FIN = r'C:\漫剧工作台\配音成片\锣影_片段'
SENT = r'C:\漫剧工作台\配音\锣影_全片\锣影_全片配音（逐句情绪）_sentences'
SHOT_IMG = r'C:\漫剧工作台\分镜图'

def load():
    return json.load(open(TASKS, encoding='utf-8')) if os.path.exists(TASKS) else {}

def save(d):
    json.dump(d, open(TASKS, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

def ids_arg():
    if '--ids' in ARGS:
        return ARGS[ARGS.index('--ids') + 1].split(',')
    return ALL_IDS

def init():
    rpc('initialize', {'protocolVersion': '2025-03-26', 'capabilities': {}, 'clientInfo': {'name': 'wb', 'version': '1.0'}}, 1)
    rpc('notifications/initialized', {}, 2)

DIALOG_START = {'01-01': 11.0, '01-03': 19.0, '01-04': 4.5}
DIALOG_GAP = {'01-04': 1.0}

def sent_idx_by_shot():
    d = {}
    for i, (shot, role, text, emo, st, sp) in enumerate(LINES, 1):
        d.setdefault(shot, []).append(i)
    return d

def build_shot_audio(sid, seconds, out_wav):
    """按镜把该镜的台词铺进 48k 单声道 wav（总长=视频秒数）"""
    by = sent_idx_by_shot()
    idxs = by.get(sid, [])
    if not idxs:
        return None
    sr = 48000
    buf = bytearray()
    pad0 = DIALOG_START.get(sid, 1.0)
    gap = DIALOG_GAP.get(sid, 0.4)
    buf += b'\x00' * (int(sr * pad0) * 2)
    for k in idxs:
        p = os.path.join(SENT, f'{k:03d}.wav')
        w = wave.open(p, 'rb')
        assert w.getframerate() == sr and w.getnchannels() == 1 and w.getsampwidth() == 2, (p, w.getframerate(), w.getnchannels())
        buf += w.readframes(w.getnframes()); w.close()
        buf += b'\x00' * (int(sr * gap) * 2)
    total = int(sr * seconds) * 2
    if len(buf) < total:
        buf += b'\x00' * (total - len(buf))
    else:
        # 台词总长超过镜长：从头压紧（仍不截断句尾则警告）
        print('WARN audio longer than shot', sid, len(buf) / 2 / sr, '>', seconds)
        buf = buf[:total]
    w = wave.open(out_wav, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(bytes(buf)); w.close()
    return out_wav

if __name__ == '__main__':
    init()
    cmd = ARGS[0] if ARGS else 'poll'
    ids = ids_arg()
    if cmd == 'submit':
        tasks = load()
        for sid in ids:
            if sid in tasks:
                print('skip', sid, tasks[sid]); continue
            img = os.path.join(SHOT_IMG, sid + '.png')
            up = upload(img)
            mid = up.get('media_id')
            r = tool('submit_video', {
                'prompt': OFFICIAL.get(sid) or video_prompt(sid), 'submode': 'single', 'single_media_id': mid,
                'aspect': '16:9', 'megapixels': '0.98', 'seconds': SECONDS[sid],
                'checkpoint': 'auto', 'seed': -1, 'count': 1, 'out_name': f'luoying_v_{sid.replace("-", "_")}',
            })
            tid = (r.get('task_ids') or [None])[0] if isinstance(r, dict) else None
            print('SUBMIT', sid, SECONDS[sid], 's ->', tid, flush=True)
            tasks[sid] = tid
            save(tasks)
    elif cmd == 'poll':
        tasks = load()
        pend = {s: t for s, t in tasks.items() if t and s in ids}
        for s, t in pend.items():
            r = tool('get_task_status', {'task_id': t})
            st = r.get('status') if isinstance(r, dict) else '?'
            print(s, t, st, (r.get('progress_text') if isinstance(r, dict) else '') or '')
    elif cmd == 'mux':
        os.makedirs(FIN, exist_ok=True)
        os.makedirs(os.path.join(FIN, '_audio'), exist_ok=True)
        for sid in ids:
            src = os.path.join(TELA_OUT, f'luoying_v_{sid.replace("-", "_")}.mp4')
            if not os.path.exists(src):
                print('missing video', sid); continue
            dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src],
                                       capture_output=True, text=True).stdout.strip())
            awav = os.path.join(FIN, '_audio', sid + '.wav')
            built = build_shot_audio(sid, SECONDS[sid], awav) if sid in sent_idx_by_shot() else None
            dst = os.path.join(FIN, sid + '.mp4')
            if built:
                cmdv = ['ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-i', built, '-map', '0:v:0', '-map', '1:a:0',
                        '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', str(SECONDS[sid]), dst]
            else:
                cmdv = ['ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-c', 'copy', dst]
            subprocess.run(cmdv, check=True)
            print('muxed', sid, 'video_dur', round(dur, 2), 'dialog', bool(built), '->', dst)
