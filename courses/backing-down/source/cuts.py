import subprocess
C=dict(d1c=('d1',42.9,None),d2a=('d2',0,15.6),d2b=('d2',48.45,66.1),d2c=('d2',94.75,None),d3a=('d3',0,12.35),d3b=('d3',52.85,64.35),d3c=('d3',100.7,None))
if __name__=='__main__':
  D='/home/claude/ha-media/2026-12-31/parts/backing-down';subprocess.run(['mkdir','-p',D])
  for k,(f,a,b) in C.items():
    subprocess.run(f"ffmpeg -v error -y -ss {a} {'-t '+str(b-a) if b else ''} -i {f}.wav -af apad=pad_dur=0.3 -b:a 192k {D}/{k}.mp3",shell=True,check=True)
