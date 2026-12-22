import numpy as np, soundfile as sf, pyworld as pw, subprocess, os, sys
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
from scipy.ndimage import gaussian_filter1d as gf
SR=24000
def tts(k,t,v,s): return k.create(t,voice=v,speed=s,lang='en-us')[0].astype(np.float64)
def cri(x,peak=360,etire=1.35,fin=1.9,formant=1.07,rauque=.24,seed=0,montee=1.0,bril=1.0):
    """voix parlée -> voix criée : hauteur, durée des voyelles, timbre tendu, grain"""
    rng=np.random.default_rng(seed); f0,t=pw.harvest(x,SR,f0_floor=70,f0_ceil=350,frame_period=5); f0=pw.stonemask(x,f0,t,SR); sp=pw.cheaptrick(x,f0,t,SR); ap=pw.d4c(x,f0,t,SR)
    n=len(f0); e=np.sqrt(sp.sum(1)); act=np.where(e>e.max()*.006)[0]; a,b=max(0,act[0]-14),min(n,act[-1]+12); f0,sp,ap=f0[a:b],sp[a:b],ap[a:b]; e=e[a:b]; n=b-a; v=f0>0
    # étirement : voyelles fortes, surtout la dernière
    w=np.ones(n); fort=gf((v&(e>e.max()*.25)).astype(float),3); w+=fort*(etire-1); vi=np.where(v&(e>e.max()*.25))[0]
    if len(vi):
        j=vi[-1]; i=j
        while i>0 and v[i-1]: i-=1
        i=max(i,j-45); w[i:j+1]+=(fin-etire)*np.hanning(j-i+3)[1:-1]*1.4
    c=np.concatenate([[0],np.cumsum(w)])[:-1]; m=int(c[-1]); q=np.interp(np.arange(m),c,np.arange(n)); ii=np.clip(np.round(q).astype(int),0,n-1); sp,ap,v2,e2=sp[ii],ap[ii],v[ii],e[ii]
    lf=np.log(np.where(v,f0,np.nan)); idx=np.arange(n); lf=np.interp(idx,idx[v],lf[v]); lf=gf(lf,2)[ii]; lf-=np.median(lf[v2]); 
    u=np.linspace(0,1,m); arc=-.30+.42*montee*np.clip(u/.7,0,1)**.8-.38*np.clip((u-.86)/.14,0,1)**1.5
    nf=peak*np.exp(np.clip(lf*1.3,-.35,.3)+arc); nf*=1+.012*np.sin(2*np.pi*6.2*np.arange(m)*.005+1)*(u>.4)+gf(rng.normal(size=m),1.5)*.028; nf=np.where(v2,nf,0)
    F=np.linspace(0,SR/2,sp.shape[1]); S=np.empty_like(sp)
    for i in range(m): S[i]=np.interp(F/formant,F,sp[i])
    g=np.interp(F,[0,250,700,1500,2600,3800,6000,12000],[-14,-9,2,9,14,11,5,0]); S*=10**(g*bril/10)
    env=np.sqrt(S.sum(1)); S*=(((env/env.max()).clip(1e-3))**-.3)[:,None]**2   # tout est fort
    ap=np.clip(ap+rauque*.25*np.interp(F,[0,1000,4000,12000],[0,.3,1,1]),0,1)
    y=pw.synthesize(nf.astype(np.float64),np.ascontiguousarray(S),np.ascontiguousarray(ap),SR,5.0)
    # grain : sous-harmonique f0/2 irrégulière
    fi=np.interp(np.arange(len(y))/SR,np.arange(m)*.005,np.where(nf>0,nf,peak)); ph=np.cumsum(fi)/SR; r=gf(rng.normal(size=len(y)),150); r/=r.std(); gr=1-rauque*(.5+.5*np.sin(np.pi*ph*1.0+r*.8))*np.clip(.7+.4*r,0,1.3); y*=gr
    return y/np.abs(y).max()
def sature(y,d=2.6):
    z=resample_poly(y,4,1); z=np.tanh(z*d+.15)-np.tanh(.15); return resample_poly(z,1,4)
def lieu(y,mix=.15,seed=1):
    rng=np.random.default_rng(seed); n=int(.55*SR); ir=rng.normal(size=n)*np.exp(-np.arange(n)/SR*9); ir=sosfilt(butter(2,[400,4500],'band',fs=SR,output='sos'),ir); ir[:int(.018*SR)]=0; ir/=np.sqrt((ir**2).sum()); w=fftconvolve(np.pad(y,(0,n)),ir)[:len(y)+n]; return np.pad(y,(0,n))+mix*w
def sortie(couches,f,drive=2.6,mix=.15):
    """couches : (signal, gain, retard s)"""
    L=max(len(y)+int(d*SR) for y,g,d in couches); o=np.zeros(L)
    for y,g,d in couches: i=int(d*SR); o[i:i+len(y)]+=y*g
    o/=np.abs(o).max(); o=sosfilt(butter(2,180,'high',fs=SR,output='sos'),o); o=sature(o,drive); o=lieu(o,mix); o/=np.abs(o).max(); 
    z=np.where(np.abs(o)>.012)[0][-1]; o=o[:z+1]; o[-1200:]*=np.linspace(1,0,1200) ; sf.write(f+'.wav',o*.9,SR)
    subprocess.run(['ffmpeg','-v','error','-y','-i',f+'.wav','-af','loudnorm=I=-10:TP=-1:LRA=4','-ar','24000','-ac','1','-b:a','56k',f+'.mp3'],check=True)
