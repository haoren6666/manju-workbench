import subprocess, os
FF='ffmpeg'
VIDEO=r'C:/漫剧工作台/夜原星湖_成片_40s_Tela转场版.mp4'
BGM=r'D:/AImusic/YuE2-Studio-3.6.0-portable-windows-x64/data/media/01a27300-d57c-7759-bc0f-3a34dc0af7c8.flac'
FINAL=r'C:/漫剧工作台/夜原星湖_成片_40s_Tela转场版.mp4'
TMP=r'C:/漫剧工作台/.tmp/mixed_tela.mp4'
dur=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',VIDEO],capture_output=True,text=True).stdout.strip()
print('dur',dur)
cmd=[FF,'-y','-loglevel','error','-i',VIDEO,'-stream_loop','-1','-i',BGM,
 '-filter_complex',
 f'[1:a]atrim=0:{dur},asetpts=PTS-STARTPTS,volume=0.45[bg];[0:a]volume=0.9[orig];'
 f'[orig][bg]amix=inputs=2:duration=first:dropout_transition=0,alimiter=limit=0.95[mix]',
 '-map','0:v','-map','[mix]','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-ac','2',
 '-t',dur,'-movflags','+faststart',TMP]
subprocess.run(cmd,check=True)
os.replace(TMP,FINAL)
print('FINAL',FINAL,os.path.getsize(FINAL),'bytes')
