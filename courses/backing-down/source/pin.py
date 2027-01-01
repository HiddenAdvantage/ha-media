import cv2,numpy as np
# Hide the lapel pin only. Tracks the pin and never touches the collar. Input: full raw 1080x1920 frame.
class Pin:
  Y0,Y1,X0,X1=740,925,575,745
  def __init__(z):z.p=(644.,834.);z.hit=z.miss=0
  def box(z,f):
    g=f[z.Y0:z.Y1,z.X0:z.X1].copy();n,lb,st,ce=cv2.connectedComponentsWithStats((g.min(2)>105).astype(np.uint8),connectivity=8);b=None
    for i in range(1,n):
      if 20<st[i,4]<550 and st[i,2]<34 and st[i,3]<34:
        d=np.hypot(ce[i][0]+z.X0-z.p[0],ce[i][1]+z.Y0-z.p[1])
        if d<22 and(b is None or d<b[0]):b=(d,i)
    if b is None:z.miss+=1;return None
    z.hit+=1;i=b[1];z.p=(ce[i][0]+z.X0,ce[i][1]+z.Y0);cx,cy=ce[i]
    m=np.zeros(g.shape[:2],np.uint8);cv2.circle(m,(int(round(cx)),int(round(cy))),16,255,-1)
    h=cv2.inpaint(g,m,5,cv2.INPAINT_TELEA);w=cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3),np.uint8)),(0,0),2)[...,None]/255.
    return (h*w+g*(1-w)).astype(np.uint8)
