import sys,cv2,numpy as np,subprocess,onnxruntime as ort
v=sys.argv[1];o=ort.SessionOptions();o.intra_op_num_threads=4
s=ort.InferenceSession('rvm.onnx',o);r=[np.zeros((1,1,1,1),np.float32)]*4;D=np.array([.3],np.float32)
W=lambda n,p:subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt {p} -s 1080x1920 -r 25 -i - -c:v libx264 -crf 6 -preset ultrafast -g 1 -pix_fmt {"yuv444p" if p=="rgb24" else "gray"} {n}.mkv'.split(),stdin=subprocess.PIPE)
A=W(v+'_f','rgb24');B=W(v+'_a','gray');c=cv2.VideoCapture(v+'.mp4');n0=0;pins=0
while 1:
  ok,f=c.read()
  if not ok:break
  F0=f;f=f[250:1500];x=f[:,:,::-1].transpose(2,0,1)[None].astype(np.float32)/255
  for _ in range(4 if n0==0 else 1):fg,a,*r=s.run(None,dict(src=x,r1i=r[0],r2i=r[1],r3i=r[2],r4i=r[3],downsample_ratio=D))
  q=(fg[0].transpose(1,2,0)*255).clip(0,255).astype(np.uint8);q_=np.zeros((1920,1080,3),np.uint8);q_[250:1500]=q;q=q_;y0,y1,x0,x1=765,890,610,708;g=q[y0:y1,x0:x1].copy();n,lb,st,_=cv2.connectedComponentsWithStats((g.min(2)>105).astype(np.uint8),connectivity=8);m=np.zeros(g.shape[:2],np.uint8)
  for i in range(1,n):
    if 20<st[i,4]<550 and st[i,0]>0 and st[i,0]+st[i,2]<x1-x0:m[lb==i]=255
  if m.any():q[y0:y1,x0:x1]=cv2.inpaint(g,cv2.dilate(m,np.ones((13,13),np.uint8)),5,cv2.INPAINT_TELEA);pins+=1
  A.stdin.write(q.tobytes());a_=np.zeros((1920,1080),np.uint8);a_[250:1500]=(a[0,0]*255).astype(np.uint8);B.stdin.write(a_.tobytes());n0+=1
for p in(A,B):p.stdin.close();p.wait()
print(v,n0,'pins',pins)

open(v+'.ok','w').write('1')
