import sys,os; sys.path[:0]=['/root/w','/root/w/b']; os.chdir('/root/w')
import numpy as np,soundfile as sf,subprocess,re,glob
import importlib.util,note as N,types
src=open('b/page.py').read().split("C=[(")[0]; M={}; exec(src,M)
from scipy.signal import resample_poly,butter,sosfilt
def ouie(y):
    ok=0;t=[]
    for a in (.15,.4,.8):
        for r in (.94,1.0):
            z=np.interp(np.arange(0,len(y),r),np.arange(len(y)),y); z=resample_poly(z,2,3); s=N.r.create_stream(); s.accept_waveform(16000,np.concatenate([np.zeros(int(a*16000)),z*.8/abs(z).max(),np.zeros(9600)]).astype(np.float32)); N.r.decode_stream(s); t.append(s.result.text.strip()[:14])
    return t
def trait(y,p,d,e):
    y=y+p*sosfilt(butter(2,[1200,4500],'band',fs=24000,output='sos'),y); y=np.tanh(d*y/abs(y).max()); o=np.concatenate([y,np.zeros(6000)])
    for q,g in((.061,.13),(.113,.08),(.19,.05)): k=int(q*24000); o[k:k+len(y)]+=e*g*y[:len(o)-k]
    return o
if __name__=='__main__':
    L=sys.argv[1:]
    for n in L:
        y=M['net'](n)
        for nom,a in (('brut',None),('leger',(.25,.8,.5)),('sansecho',(.25,1.,0))):
            t=ouie(y if a is None else trait(y,*a)); g=sum(bool(re.search(r'\bburn' if '_out' not in n else r'burn(ed)?\W*out',x,re.I)) for x in t); print(n,nom,f'{g}/6',t if nom=='brut' else '',flush=True)
