import cv2,numpy as np,sys
c=cv2.VideoCapture(sys.argv[1]);o=[]
for n in map(int,sys.argv[2:]):
  c.set(1,n);r,f=c.read();o.append(cv2.resize(f,(300,533)))
while len(o)%9:o.append(np.zeros_like(o[0]))
cv2.imwrite('chk.jpg',np.vstack([np.hstack(o[i:i+9]) for i in range(0,len(o),9)]))
