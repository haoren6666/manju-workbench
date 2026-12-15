import json, os, subprocess, sys

TMP = r'C:\漫剧工作台\.tmp'
OUT_VID = r'C:\tela\Tela-H3-Studio-main\outputs\videos'
FINAL = r'C:\漫剧工作台\夜原星湖_成片_40s_调色版.mp4'
FFMPEG = 'ffmpeg'

man = json.load(open(TMP + r'\manifest.json', encoding='utf-8'))
# 镜头1是单独验证生成的，补进清单头部
man.insert(0, {'shot':1, 'video':'v01_star_lake_grasslight.mp4',
               'video_path': OUT_VID + r'\v01_star_lake_grasslight.mp4', 'seconds':6})
man.sort(key=lambda x: x['shot'])

print('=== clips ===')
for m in man:
    ok = os.path.exists(m['video_path'])
    print(f"shot{m['shot']}: {m['video']} exists={ok}")
if not all(os.path.exists(m['video_path']) for m in man):
    sys.exit('missing clips')

# 统一规格：1280x720, 25fps, h264 + aac，音轨缺失补静音
segdir = TMP + r'\segs'
os.makedirs(segdir, exist_ok=True)
segs = []
for m in man:
    out = segdir + rf"\seg_grade{m['shot']}.mp4"
    # 镜头2/3/5背景偏灰白，统一压暗偏蓝紫向镜头1/6靠拢
    grade = ('eq=brightness=-0.05:contrast=1.06:saturation=0.88:gamma=0.88,'
             'colorbalance=rs=-0.08:gs=-0.02:bs=0.12:rm=-0.05:gm=0:bm=0.10:rh=-0.02:gh=0:bh=0.08,'
             if m['shot'] in (2,3,5) else '')
    vf = grade + 'scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2,fps=25'
    cmd = [FFMPEG,'-y','-loglevel','error','-i',m['video_path'],
           '-vf',vf,
           '-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p',
           '-af','aresample=async=1:first_pts=0','-c:a','aac','-b:a','128k',
           '-ar','48000','-ac','2','-t',str(m['seconds']), out]
    print('encode', m['shot'])
    subprocess.run(cmd, check=True)
    segs.append(out)

# 片尾 0.3s 黑场（带静音）
black = segdir + r'\black.mp4'
subprocess.run([FFMPEG,'-y','-loglevel','error','-f','lavfi','-i','color=c=black:s=1280x720:r=25:d=0.3',
                '-f','lavfi','-i','anullsrc=r=48000:cl=stereo',
                '-c:v','libx264','-pix_fmt','yuv420p','-c:a','aac','-shortest', black], check=True)

lst = segdir + r'\list.txt'
with open(lst,'w',encoding='utf-8') as f:
    for s in segs:
        f.write(f"file '{s.replace(chr(92),'/')}'\n")
    f.write(f"file '{black.replace(chr(92),'/')}'\n")

print('=== concat ===')
subprocess.run([FFMPEG,'-y','-loglevel','error','-f','concat','-safe','0','-i',lst,
                '-c','copy','-movflags','+faststart', FINAL], check=True)
print('FINAL:', FINAL, os.path.getsize(FINAL), 'bytes')
