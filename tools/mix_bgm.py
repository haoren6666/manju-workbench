import json, os, subprocess, sys, urllib.request

BASE = 'http://127.0.0.1:8791'
TMP = r'C:\漫剧工作台\.tmp'
VIDEO = r'C:\漫剧工作台\夜原星湖_成片_40s_转场版.mp4'
FINAL = r'C:\漫剧工作台\夜原星湖_成片_40s_最终版.mp4'
FFMPEG = 'ffmpeg'

def get(p):
    with urllib.request.urlopen(BASE+p, timeout=15) as r:
        return json.loads(r.read().decode())

# 从库里找刚生成的 BGM（按 client_ref 前缀匹配）
client_ref = 'yexinghu_bgm_'
songs = get('/v1/library/songs')
cand = [s for s in songs if client_ref in json.dumps(s.get('generation_settings') or {}, ensure_ascii=False)
        or client_ref in json.dumps(s.get('replay_request') or {}, ensure_ascii=False)
        or 'ethereal dreamy fairy-tale' in (s.get('caption') or '')]
if not cand:
    sys.exit('BGM not found in library yet')
bgm = cand[0]
bgm_path = bgm['audio_path']
print('BGM:', bgm['title'], bgm_path)
if not os.path.exists(bgm_path):
    sys.exit('BGM file missing')

# 视频时长
dur = subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',VIDEO],
                     capture_output=True, text=True).stdout.strip()
print('VIDEO duration:', dur)

# 混音：BGM 裁到视频时长，音量降到 0.32（背景垫底），与原音轨(0.9)叠加
cmd = [FFMPEG,'-y','-loglevel','error',
       '-i', VIDEO, '-stream_loop','-1','-i', bgm_path,
       '-filter_complex',
       f'[1:a]atrim=0:{dur},asetpts=PTS-STARTPTS,volume=0.45[bg];'
       f'[0:a]volume=0.9[orig];'
       f'[orig][bg]amix=inputs=2:duration=first:dropout_transition=0,alimiter=limit=0.95[mix]',
       '-map','0:v','-map','[mix]',
       '-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-ac','2',
       '-t',dur,'-movflags','+faststart', FINAL]
subprocess.run(cmd, check=True)
print('FINAL:', FINAL, os.path.getsize(FINAL), 'bytes')
print('DURATION:', subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',FINAL],
      capture_output=True, text=True).stdout.strip())
