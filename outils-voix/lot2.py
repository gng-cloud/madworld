import sys,time,re; from hurle import *
part=int(sys.argv[1]); LIM=float(sys.argv[2]); base=int(sys.argv[3]); seul=sys.argv[4:]; t0=time.time()
L={'engine':["Start your engine!!!"],'go':["Go!!!","GOOO!!!"],'check':["Check point!!!","Checkpoint!!!"],'burnout':["Burn out!!!","Burnout!!!"],'burn':["Burn!!!","Burrrn!!!"],'harpon':["Hooked! Let's go!!!"]}
if seul: L={k:L[k] for k in seul}
ATT={'engine':['start your engine','start your engines'],'go':['go','goo','gooo'],'check':['check point','checkpoint'],'burnout':['burn out','burnout'],'burn':['burn'],'harpon':['hooked lets go']}
nz=lambda t:re.sub('[^a-z ]','',t.lower()).strip()
P=[prompt(sf.read(x)[0]) for x in ('h/hurle_ref.wav','h/p_fenrir_350.wav')]; bon={k:0 for k in L}
for tour in range(20):
    for k,ts in L.items():
        if time.time()-t0>LIM: sys.exit()
        if bon[k]>=4: continue
        i=(tour+part)%2; s=base+tour*11+part; t=ts[tour%len(ts)]; y=dire(P[i],t,[.8,1.2][tour//2%2],.75,.4,s,60)
        if len(y)<5000: continue
        m=mes(y)
        if nz(m.split('| ')[1]) in ATT[k]: bon[k]+=1; f=f'l/{k}_{part}_{s}'; sf.write(f+'.wav',y,SR); print(round(time.time()-t0),f,'ref',i,m,flush=True)
