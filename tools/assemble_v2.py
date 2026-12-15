import json, os, subprocess, sys

TMP = r'C:\漫剧工作台\.tmp'
SEGS = TMP + r'\segs'
OUT = r'C:\漫剧工作台\夜原星湖_成片_40s_转场版.mp4'
FFMPEG = 'ffmpeg'

# 调色后的分段（assemble.py 已生成 seg_grade*.mp4）
clips = [SEGS + rf'\seg_grade{i}.mp4' for i in range(1,7)]
durs  = [5.88, 7.0, 5.88, 7.0, 8.0, 5.88]
TD = 0.25  # 转场时长

for c in clips:
    if not os.path.exists(c): sys.exit('missing ' + c)

# 链式 xfade：每段与前一段结果做淡入白过渡
# offset = 累积时长 - 转场时长
inputs = []
for c in clips:
    inputs += ['-i', c]

filters = []
labels = ['v0','a0']
prev_v, prev_a = '[0:v]', '[0:a]'
acc = durs[0]
for i in range(1, len(clips)):
    off = acc - TD
    ov, oa = f'v{i}', f'a{i}'
    filters.append(
        f'{prev_v}[{i}:v]xfade=transition=fadewhite:duration={TD}:offset={off:.3f}[{ov}];'
        f'{prev_a}[{i}:a]acrossfade=d={TD:.3f}:c1=tri:c2=tri[{oa}]'
    )
    prev_v, prev_a = f'[{ov}]', f'[{oa}]'
    acc += durs[i] - TD

# 片尾 0.3s 黑场
filters.append(
    f'{prev_v}fade=t=out:st={acc-0.3:.3f}:d=0.3[vout];'
    f'{prev_a}afade=t=out:st={acc-0.3:.3f}:d=0.3[aout]'
)
fc = ';'.join(filters)

cmd = [FFMPEG,'-y','-loglevel','error'] + inputs + [
    '-filter_complex', fc,
    '-map','[vout]','-map','[aout]',
    '-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p',
    '-c:a','aac','-b:a','128k','-ar','48000','-ac','2',
    '-movflags','+faststart', OUT
]
print('CMD len', len(cmd))
print('FC:', fc[:800])
subprocess.run(cmd, check=True)
print('OUT:', OUT, os.path.getsize(OUT), 'bytes')
print('DURATION:', subprocess.run(
    ['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',OUT],
    capture_output=True, text=True).stdout.strip())
