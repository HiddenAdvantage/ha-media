import cv2,numpy as np
def plate(vid):
  # clean background: fit a smooth surface to pixels far from him
  c=cv2.VideoCapture(vid);F=[]
  while 1:
    r,f=c.read()
    if not r:break
    F.append(f)
  s=np.stack([cv2.resize(f,(108,192),interpolation=cv2.INTER_AREA) for f in F[::10]]).astype(np.float32)
  med=np.median(s,0);sd=s.std(0).max(-1)
  yy,xx=np.mgrid[0:192,0:108]/100.;ok=(sd<4)&((abs(xx-.54)>.45)|(yy<.30))
  A=np.stack([np.ones_like(xx),xx,yy,xx*xx,yy*yy,xx*yy,xx**3,yy**3,xx*xx*yy,xx*yy*yy,xx**4,yy**4,xx*xx*yy*yy],-1)
  P=np.stack([(A@np.linalg.lstsq(A[ok],med[...,k][ok],rcond=None)[0]) for k in range(3)],-1)
  print('fit err',abs(P-med)[ok].mean(),ok.mean());return F,cv2.resize(P.astype(np.float32),(1080,1920),interpolation=cv2.INTER_CUBIC)
if __name__=='__main__':
  F,P=plate('av1.mp4')
  L=cv2.imread('look.jpg');o=[cv2.resize(L,(540,960))]
  for k in(0,60):
    q=np.clip(F[k]/P*252,0,255).astype(np.uint8);o+=[cv2.resize(F[k],(540,960)),cv2.resize(q,(540,960))]
  cv2.imwrite('ff.jpg',np.hstack(o))
  for n,(y,x) in {'jacket':(760,300),'shirt':(900,540),'cheek':(560,470)}.items():print(n,L[y-8:y+8,x-8:x+8].mean((0,1)).round(),F[60][y-8:y+8,x-8:x+8].mean((0,1)).round())
