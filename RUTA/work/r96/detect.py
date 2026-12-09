import subprocess, numpy as np, json
from scipy import ndimage
W,H=270,480
p=subprocess.Popen(["ffmpeg","-v","error","-i","reel-96/assets/voice.mp4","-vf","scale=%d:%d"%(W,H),"-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE)
boxes=[];n=0
while True:
    b=p.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    a=np.frombuffer(b,np.uint8).reshape(H,W,3).astype(int)
    R,G,B=a[...,0],a[...,1],a[...,2]
    lum=(R*3+G*6+B)/10
    m=(lum>178)&(B>=R-4)
    m=ndimage.binary_opening(m,iterations=2)
    m=ndimage.binary_closing(m,iterations=3)
    lab,k=ndimage.label(m)
    best=None
    if k:
        sizes=ndimage.sum(m,lab,range(1,k+1))
        i=int(np.argmax(sizes))
        if sizes[i]>350:
            ys,xs=np.where(lab==i+1)
            best=[int(xs.min()),int(ys.min()),int(xs.max()),int(ys.max()),int(sizes[i])]
    boxes.append(best);n+=1
json.dump(boxes,open("work/r96/boxes.json","w"))
print(n,sum(1 for b in boxes if b))
