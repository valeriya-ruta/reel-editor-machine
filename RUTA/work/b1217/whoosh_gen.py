import numpy as np, wave, subprocess
SR=48000; rng=np.random.default_rng(7)
def env(n,a,peak):
    t=np.arange(n)/SR; e=np.where(t<peak,(t/peak)**a,np.exp(-(t-peak)*6)); return e
def bandnoise(n,f0,f1,q=0.25):
    # sweeping bandpass via FFT chunks (simple): filter noise in overlapping frames
    x=rng.standard_normal(n); out=np.zeros(n); fr=2048; hop=512; w=np.hanning(fr)
    for i in range(0,n-fr,hop):
        c=np.fft.rfft(x[i:i+fr]*w); f=np.fft.rfftfreq(fr,1/SR)
        fc=f0*(f1/f0)**(i/n); g=np.exp(-0.5*(np.log(f/fc+1e-9)/q)**2); out[i:i+fr]+=np.fft.irfft(c*g)
    return out/np.abs(out).max()
def bell(n,f,dec=2.5,parts=(1,2.76,5.4,8.93),amps=(1,.5,.25,.12)):
    t=np.arange(n)/SR; return sum(a*np.sin(2*np.pi*f*p*t)*np.exp(-t*dec*(1+p*0.3)) for p,a in zip(parts,amps))
def place(buf,s,at): i=int(at*SR); buf[i:i+len(s)]+=s[:len(buf)-i]
def save(name,x,stereo_w=0.003):
    x=x/np.abs(x).max()*0.89; d=int(stereo_w*SR)
    L=x; R=np.concatenate([np.zeros(d),x[:-d]]) if d else x
    y=(np.stack([L,R],1)*32767).astype(np.int16)
    with wave.open(f'/tmp/wh/{name}.wav','wb') as f: f.setnchannels(2);f.setsampwidth(2);f.setframerate(SR);f.writeframes(y.tobytes())
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'/tmp/wh/{name}.wav','-b:a','192k',f'/mnt/project-files/batch-1217/whoosh/{name}.mp3'],check=True)
T=lambda s:int(s*SR)
# 1: fast whoosh up into a bright bell ring
n=T(1.6); x=np.zeros(n); w=bandnoise(T(0.45),400,6000)*env(T(0.45),2,0.38); place(x,w,0)
place(x,0.7*bell(T(1.2),1318,2.2),0.36); save('whoosh-1-bell-ring',x)
# 2: reverse-cymbal riser into a "ting"
n=T(1.8); x=np.zeros(n); r=bandnoise(T(0.8),2000,9000,0.4)*(np.linspace(0,1,T(0.8))**3); place(x,r,0)
place(x,0.8*bell(T(1.0),2093,3.5,(1,2.0,3.0),(1,.35,.15)),0.8); save('whoosh-2-riser-ting',x)
# 3: airy swoosh past + shimmer (random high chimes)
n=T(1.8); x=np.zeros(n); w=bandnoise(T(0.6),300,3500,0.3)*np.sin(np.linspace(0,np.pi,T(0.6)))**1.5; place(x,w,0)
for k in range(9): place(x,0.25*bell(T(0.9),rng.choice([2637,3136,3520,3951,4699]),4.5,(1,2.0),(1,.3)),0.3+k*0.06)
save('whoosh-3-air-shimmer',x)
# 4: deep whoosh + phone-like double ring
n=T(1.7); x=np.zeros(n); w=bandnoise(T(0.5),150,2500,0.3)*env(T(0.5),1.5,0.4); place(x,w,0)
t=np.arange(T(0.9))/SR; ring=(np.sin(2*np.pi*1400*t)+np.sin(2*np.pi*1750*t))*(np.sin(2*np.pi*20*t)>0)*np.exp(-t*2.5)
place(x,0.4*ring,0.42); save('whoosh-4-whoosh-ring',x)
