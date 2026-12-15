import os, subprocess, json
TMP = r'C:\漫剧工作台\.tmp'
D = TMP + r'\with_tela'
FF = 'ffmpeg'
FINAL = r'C:\漫剧工作台\夜原星湖_成片_40s_Tela转场版.mp4'

def dur(f):
    return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration',
        '-of','csv=p=0',f], capture_output=True, text=True).stdout.strip())

def run(args, desc=''):
    r = subprocess.run(args, capture_output=True, text=True)
    if r.returncode: print('FAIL', desc, r.stderr[-800:]); raise SystemExit(1)

# 步骤1: 复合段 = seg4 + Tela转场 + seg5（硬切，首尾帧连续）
# 先按25fps统一后 concat -c copy（三段已同规格）
lst = D + r'\list_mid.txt'
with open(lst,'w',encoding='utf-8') as f:
    for n in ['s4','TRANS','s5']:
        f.write(f"file '{D}\\{n}.mp4'\n".replace('\\','/'))
mid = D + r'\mid_compound.mp4'
run([FF,'-y','-loglevel','error','-f','concat','-safe','0','-i',lst,'-c','copy',mid], 'concat mid')
print('mid compound:', dur(mid))

# 步骤2: 组装序列 seg1 seg2 seg3 [mid] seg6
# 切点: 1-2白光, 2-3白光, 3-mid白光, mid-6白光
segs = [D+r'\s1.mp4', D+r'\s2.mp4', D+r'\s3.mp4', mid, D+r'\s6.mp4']
durs = [dur(x) for x in segs]
print('durs:', durs)
TD = 0.25

inputs = []
for s in segs: inputs += ['-i', s]

fc = []
prev_v, prev_a = '[0:v]', '[0:a]'
acc = durs[0]
for i in range(1, len(segs)):
    off = acc - TD
    fc.append(f'{prev_v}[{i}:v]xfade=transition=fadewhite:duration={TD}:offset={off:.3f}[v{i}];'
              f'{prev_a}[{i}:a]acrossfade=d={TD}:c1=tri:c2=tri[a{i}]')
    prev_v, prev_a = f'[v{i}]', f'[a{i}]'
    acc += durs[i] - TD

fc.append(f'{prev_v}fade=t=out:st={acc-0.3:.3f}:d=0.3[vout];'
          f'{prev_a}afade=t=out:st={acc-0.3:.3f}:d=0.3[aout]')
fc_str = ';'.join(fc)

run([FF,'-y','-loglevel','error'] + inputs + [
    '-filter_complex', fc_str, '-map','[vout]','-map','[aout]',
    '-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p',
    '-c:a','aac','-b:a','128k','-ar','48000','-ac','2',
    '-movflags','+faststart', FINAL], 'final assemble')

print('FINAL:', FINAL, os.path.getsize(FINAL), 'bytes', dur(FINAL))
