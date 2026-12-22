import sys,os; sys.path[:0]=['/root/w','/root/w/b']; os.chdir('/root/w')
import time,numpy as np,soundfile as sf,cb,hgen
T={'moteurs':'Start your engine!','go':'Go!','gogo':'Go! Go! Go!','check':'Checkpoint!','check2':'Check point!','hook':"Hooked! Let's go!",'hook2':'Hooked him! Hold on tight!','boom':"Boom! Who's next?",'final':'Final lap! Go! Go! Go!','win':'Yeah! We own this desert!','epave':"Damn! We're done for!",'touche':'They got us! Break loose!'}
V=type('V',(),{'run':lambda s,_,d:(setattr(s,'t',d['speech_tokens']),[np.zeros((1,10))])[1]})()
real=cb.dec
def go(a,g0,n,cles):
    t0=time.time(); r=hgen.ref(a); P=cb.prompt(r); C=cb.prompt(r[:int(2.6*24000)]); cb.dec=V; L=[]
    for s in range(g0,g0+n):
        for k in cles:
            m=30+4*len(T[k]); cb.dire(P,T[k],ex=[.7,1.0][s%2],temp=.75,cfg=.3 if s%3 else .5,seed=s,maxi=m); q=V.t[0,P[1].shape[1]:]
            if 6<len(q)<m: L.append((k,s,q))
    print(a,cles,len(L),'%.0fs'%(time.time()-t0),flush=True)
    x=[];pos=[]
    def rend():
        y=real.run(None,{'speech_tokens':np.concatenate([C[1],np.array([x+[4299]*4],np.int64)],1),'speaker_embeddings':P[2],'speaker_features':C[3]})[0].squeeze()
        for k,s,i,n in pos: sf.write(f'b/m/{a}_{k}_{s}.wav',y[(i-1)*960:(i+n+2)*960],24000)
    for k,s,q in L:
        x+=[4299]*4; pos.append((k,s,len(x),len(q))); x+=list(q)
        if len(x)>220: rend(); x=[];pos=[]
    if pos: rend()
    print(a,'fini %.0fs'%(time.time()-t0),flush=True)
go(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4].split(','))
