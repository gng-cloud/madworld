import sys,time,os; sys.path.insert(0,'/root/w'); os.chdir('/root/w')
import numpy as np,soundfile as sf,cb
from scipy.signal import resample_poly
A={'1005':'DFA_ANG_XX IEO_ANG_HI ITH_ANG_XX TSI_ANG_XX','1035':'IEO_ANG_HI DFA_ANG_XX TIE_ANG_XX TSI_ANG_XX','1048':'IEO_ANG_HI IWL_ANG_XX ITH_ANG_XX DFA_ANG_XX','1086':'IEO_ANG_HI TIE_ANG_XX WSI_ANG_XX DFA_ANG_XX','1003':'ITH_ANG_XX IEO_ANG_HI TIE_ANG_XX IOM_ANG_XX','1009':'IEO_ANG_HI IOM_ANG_XX TIE_ANG_XX DFA_ANG_XX'}
T={'burn':'Burn!','out':'Burn out!','trio':'Burn! Burn! Burn!'}
def ref(a):
    o=[]
    for c in A[a].split():
        y,s=sf.read(f'b/x/data/AudioWAV/{a}_{c}.wav'); y=resample_poly(y,3,2); e=np.sqrt(np.convolve(y**2,np.ones(480)/480,'same')); i=np.where(e>e.max()*.05)[0]; y=y[max(0,i[0]-600):i[-1]+1500]; o+=[y/abs(y).max()*.8,np.zeros(1500)]
    r=np.concatenate(o); sf.write(f'b/ref_{a}.wav',r,24000); return r
if __name__=='__main__':
    t0=time.time(); lim=float(sys.argv[1]); P={a:cb.prompt(ref(a)) for a in sys.argv[2:]}; print('prompt',time.time()-t0)
    for s in range(40):
        for a in P:
            for k in T:
                f=f'b/g/{a}_{k}_{s}.wav'
                if os.path.exists(f): continue
                if time.time()-t0>lim: print('fin',s,time.time()-t0); sys.exit()
                y=cb.dire(P[a],T[k],ex=[.8,1.2,1.6][s%3],temp=.8,cfg=[.3,.5][s%2],seed=s,maxi=70 if k=='trio' else 40); sf.write(f,y,24000)
