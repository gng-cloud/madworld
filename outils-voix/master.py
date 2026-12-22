from essai import *; from cri import sortie
import glob,json,os; os.makedirs('j',exist_ok=True); SR=24000
def coupe(y):
    e=np.sqrt(np.convolve(y**2,np.ones(480)/480,'same')); i=np.where(e>e.max()*.02)[0]; return y[max(0,i[0]-700):i[-1]+1200]/abs(y).max()
def tient(y,k):  # tient la voyelle, hauteur inchangée
    f0,t=pw.harvest(y,SR,f0_floor=150,f0_ceil=650); sp=pw.cheaptrick(y,f0,t,SR); ap=pw.d4c(y,f0,t,SR); n=len(f0); e=np.sqrt(sp.sum(1)); v=(f0>0)&(e>e.max()*.3); i=np.where(v)[0]; w=np.ones(n); a,b=i[0],i[-1]; w[a:b+1]+=(k-1)*1.6*np.hanning(b-a+3)[1:-1]
    c=np.concatenate([[0],np.cumsum(w)])[:-1]; m=int(c[-1]); q=np.interp(np.arange(m),c,np.arange(n)); r=np.clip(np.round(q).astype(int),0,n-1); f=f0[r].copy(); g=f>0; u=np.arange(m)*.005; f[g]*=(1+.012*np.sin(2*np.pi*6*u))[g]
    return pw.synthesize(f,np.ascontiguousarray(sp[r]),np.ascontiguousarray(ap[r]),SR,5.)
def fin(src,dst,k=0,drive=1.7,mix=.12):
    y=coupe(sf.read(src)[0]); y=tient(y,k) if k else y; sortie([(y,1,0),(y,.16,.11)],dst,drive,mix)
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',dst+'.mp3','-ar','24000','-f','f32le','-'],capture_output=True).stdout,np.float32).astype(np.float64); print(dst,k,mes(a),flush=True)
if __name__=='__main__':
    for n in ('0_0_0','0_107_0','0_107_2'):
        for k in (0,1.5,2): fin('i/burn_'+n+'.wav',f'j/burn_{n}_{k}',k)
    for f in ('harpon1_0_0_0','harpon1_1_201_0','harpon1_1_208_0','harpon2_0_0_0','harpon3_1_201_0','touche_0_0_0','detruit1_1_1_0','detruit2_0_0_0','depart_0_0_0','dernier_1_201_0','victoire_0_0_0'): fin(f'i/{f}.wav','j/'+f)
