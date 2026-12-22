# tokens de toutes les prises, puis un seul decodage groupé par acteur
import sys,time,os; sys.path[:0]=['/root/w','/root/w/b']; os.chdir('/root/w')
import numpy as np,soundfile as sf,cb,hgen
T={'burn':'Burn!','out':'Burn out!','trio':'Burn! Burn! Burn!','yeah':'Yeah! Burn!','caps':'BURN!!!'}
real=cb.dec
class Vol:
    def run(s,_,d): s.t=d['speech_tokens']; return [np.zeros((1,10))]
def go(a,s0,lim,cles):
    t0=time.time(); r=hgen.ref(a); P=cb.prompt(r); C=cb.prompt(r[:int(2.6*24000)]); v=Vol(); cb.dec=v; L=[]; s=s0
    while time.time()-t0<lim and s<s0+12:
        for k in cles:
            m=60 if k in('trio','yeah') else 32
            cb.dire(P,T[k],ex=[.7,1.1,1.5][s%3],temp=.8,cfg=[.3,.5][s%2],seed=s,maxi=m); q=v.t[0,P[1].shape[1]:]
            if 6<len(q)<m: L.append((k,s,q))
        s+=1
    print(a,'prises',len(L),'graines',s-s0,'%.0fs'%(time.time()-t0),flush=True)
    for g in range(0,len(L),9):
        x=[];pos=[]
        for k,s,q in L[g:g+9]: x+=[4299]*4; pos.append((k,s,len(x),len(q))); x+=list(q)
        x+=[4299]*4; y=real.run(None,{'speech_tokens':np.concatenate([C[1],np.array([x],np.int64)],1),'speaker_embeddings':P[2],'speaker_features':C[3]})[0].squeeze(); u=len(y)/len(x)
        for k,s,i,n in pos: sf.write(f'b/k/{a}_{k}_{s}.wav',y[int((i-1)*u):int((i+n+2)*u)],24000)
    print(a,'fini %.0fs'%(time.time()-t0),u,flush=True)
if __name__=='__main__': go(sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),sys.argv[4].split(','))
