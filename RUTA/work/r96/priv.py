import subprocess, numpy as np, json, math
from PIL import Image, ImageFilter
W,H,FPS=1080,1920,30
boxes=json.load(open("work/r96/boxes.json"))
N=len(boxes)
WIN=[(15.0,29.6),(37.5,66.9)]
def inwin(i): t=i/FPS; return any(a<=t<=b for a,b in WIN)
# smoothed per-frame box (full-res), union over +-3 frames, hold up to 10 frames
B=[None]*N
for i in range(N):
    if not inwin(i): continue
    cand=[boxes[j] for j in range(max(0,i-2),min(N,i+3)) if boxes[j] and inwin(j)]
    if not cand:
        for j in range(i-1,max(-1,i-11),-1):
            if boxes[j]: cand=[boxes[j]];break
    if cand:
        x0=min(c[0] for c in cand);y0=min(c[1] for c in cand);x1=max(c[2] for c in cand);y1=max(c[3] for c in cand)
        w,h=x1-x0,y1-y0
        B[i]=[max(0,int((x0-.04*w)*4)),max(0,int((y0-.03*h)*4)),min(W,int((x1+.04*w)*4)),min(H,int((y1+.03*h)*4))]
# zoom windows: (t0,t1,peak) ease in/out 0.35s
ZW=[(25.0,27.6,1.22),(38.4,41.6,1.38)]
def zoom(i):
    t=i/FPS
    for a,b,p in ZW:
        if a-0.35<=t<=b+0.35:
            if t<a: k=(t-(a-0.35))/0.35
            elif t>b: k=1-(t-b)/0.35
            else: k=1
            k=0.5-0.5*math.cos(math.pi*max(0,min(1,k)))
            return 1+(p-1)*k
    return 1.0
# phone centre, smoothed
ctr=[None]*N
last=(W/2,H/2)
for i in range(N):
    if B[i]: last=((B[i][0]+B[i][2])/2,(B[i][1]+B[i][3])/2)
    ctr[i]=last
def sm(i,r=10):
    xs=[ctr[j] for j in range(max(0,i-r),min(N,i+r+1))]
    return (sum(x[0] for x in xs)/len(xs),sum(x[1] for x in xs)/len(xs))
rd=subprocess.Popen(["ffmpeg","-v","error","-i","reel-96/assets/voice_pre.mp4","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
wr=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","%dx%d"%(W,H),"-r","30","-i","-","-i","reel-96/assets/voice_pre.mp4",
  "-map","0:v","-map","1:a","-c:v","libx264","-crf","14","-preset","fast","-pix_fmt","yuv420p","-c:a","copy","-r","30","reel-96/assets/voice.mp4"],stdin=subprocess.PIPE)
i=0
while True:
    b=rd.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    f=np.frombuffer(b,np.uint8).reshape(H,W,3).copy()
    if B[i]:
        x0,y0,x1,y1=B[i]
        reg=f[y0:y1,x0:x1]
        r=np.asarray(Image.fromarray(reg).filter(ImageFilter.GaussianBlur(30))).astype(np.float32)
        hh,ww=reg.shape[:2]
        yy=np.minimum(np.arange(hh),np.arange(hh)[::-1])[:,None]; xx=np.minimum(np.arange(ww),np.arange(ww)[::-1])[None,:]
        a=np.clip(np.minimum(yy,xx)/24.0,0,1)[...,None]
        f[y0:y1,x0:x1]=(r*a+reg.astype(np.float32)*(1-a)).astype(np.uint8)
    z=zoom(i)
    if z>1.001:
        cw,ch=W/z,H/z
        cx,cy=sm(i)
        # bias: keep her face region in view—pull centre 35% toward frame centre
        cx=cx*.65+W/2*.35; cy=cy*.65+H/2*.35
        x0=min(max(cx-cw/2,0),W-cw); y0=min(max(cy-ch/2,0),H-ch)
        f=np.asarray(Image.fromarray(f).resize((W,H),Image.BICUBIC,box=(x0,y0,x0+cw,y0+ch)))
    wr.stdin.write(f.tobytes()); i+=1
wr.stdin.close(); wr.wait(); print("frames",i)
