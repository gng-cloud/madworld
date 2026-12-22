from essai import *; from cri import sature,lieu; from scipy.ndimage import gaussian_filter1d as gf; from scipy.signal import butter,sosfilt
SR=24000
def coupe(y):
    e=np.sqrt(np.convolve(y**2,np.ones(480)/480,'same')); i=np.where(e>e.max()*.02)[0]; return y[max(0,i[0]-700):i[-1]+1200]/abs(y).max()
def hurle(y,f=430,tient=1.0,tilt=1.0,grain=.22,formant=1.05,seed=0,comp=.5):
    """cri naturel -> hurlement : plus haut, voyelles tenues, énergie dans 1-4 kHz, voix qui racle"""
    y=coupe(y); rng=np.random.default_rng(seed); f0,t=pw.harvest(y,SR,f0_floor=110,f0_ceil=650); sp=pw.cheaptrick(y,f0,t,SR); ap=pw.d4c(y,f0,t,SR); n=len(f0); v=f0>0; e=np.sqrt(sp.sum(1)); fort=v&(e>e.max()*.3)
    w=1+gf(fort.astype(float),4)*(tient-1); c=np.concatenate([[0],np.cumsum(w)])[:-1]; m=int(c[-1]); r=np.clip(np.round(np.interp(np.arange(m),c,np.arange(n))).astype(int),0,n-1)
    k=f/np.median(f0[fort]); nf=f0[r]*max(1,k); nf=np.where(nf>0,np.clip(nf*(1+gf(rng.normal(size=m),1.2)*.03),0,620),0); F=np.linspace(0,SR/2,sp.shape[1]); g=np.interp(F,[0,300,800,1400,2600,4000,6500,12000],[-14,-10,0,7,10,8,2,-3])*tilt
    S=np.array([np.interp(F/formant,F,sp[i]) for i in r])*10**(g/10); E=np.sqrt(S.sum(1)); S*=((np.maximum(E/E.max(),.02))**-comp)[:,None]; A=np.clip(ap[r]+grain*.3*np.interp(F,[0,1500,5000,12000],[0,.4,1,1]),0,1)
    z=pw.synthesize(nf,np.ascontiguousarray(S),np.ascontiguousarray(A),SR,5.); ph=np.cumsum(np.interp(np.arange(len(z))/SR,np.arange(m)*.005,np.where(nf>0,nf,f)))/SR; q=gf(rng.normal(size=len(z)),200); q/=q.std()
    z*=1-grain*(.5+.5*np.sin(np.pi*ph+q*.7)); return z/abs(z).max()
def finir(couches,f,drive=2.4,mix=.12):
    L=max(len(y)+int(d*SR) for y,g,d in couches); o=np.zeros(L)
    for y,g,d in couches: i=int(d*SR); o[i:i+len(y)]+=y*g
    o=sosfilt(butter(2,190,'high',fs=SR,output='sos'),o/abs(o).max()); o=lieu(sature(o,drive),mix); o/=abs(o).max(); z=np.where(abs(o)>.012)[0][-1]; o=o[:z+1]; o[-1200:]*=np.linspace(1,0,1200); sf.write(f+'.wav',o*.9,SR)
    subprocess.run(['ffmpeg','-v','error','-y','-i',f+'.wav','-af','loudnorm=I=-9:TP=-1:LRA=3','-ar','24000','-ac','1','-b:a','56k',f+'.mp3'],check=True)
def lire(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ar','24000','-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32).astype(np.float64)
