import sys, subprocess, numpy as np
f = sys.argv[1]
W, H = 180, 320
p = subprocess.run(["ffmpeg","-v","error","-i",f,"-vf","fps=2,scale=%d:%d"%(W,H),"-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout
a = np.frombuffer(p, np.uint8).reshape(-1, H, W, 3).astype(int)
r,g,b = a[...,0],a[...,1],a[...,2]
m = (abs(r-30)<25)&(abs(g-75)<25)&(abs(b-165)<30)
c = m.reshape(len(a),-1).sum(1)
hits = [(i/2, int(x)) for i,x in enumerate(c) if x>120]
print(f, hits[:12])
