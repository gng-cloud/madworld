import sys,time,re,json,itertools; from essai import *; import os; os.makedirs('i',exist_ok=True)
part=int(sys.argv[1]); t0=time.time(); LIM=float(sys.argv[2]); base=int(sys.argv[3]) if len(sys.argv)>3 else 0; seul=sys.argv[4:] 
L={'burn':['Burn!!!','Burn! Burn!!!','BURN!'],'harpon1':["Hooked! Let's go!!!"],'harpon2':["Gotcha! Reel him in!!!"],'harpon3':["Hooked him! Hold on tight!!!"],'touche':["They got us! Break loose!!!"],'detruit1':["Boom! Scrap metal!!!"],'detruit2':["Boom! Who's next?!"],'depart':["Go! Go! Go!!!"],'dernier':["Final lap! Go! Go! Go!!!"],'victoire':["Yeah! We own this desert!!!"],'epave':["Oh no! We're done for!!!","No!!! We're wrecked!!!"]}
if seul: L={k:L[k] for k in seul}
nz=lambda t:re.sub('[^a-z ]','',t.lower()).split()
ref='h/p_fenrir_350.wav' if part<9 else ''; P=prompt(sf.read(ref)[0]); bon={k:0 for k in L}; n=0
for tour in range(9):
    for k,ts in L.items():
        for t in ts:
            if time.time()-t0>LIM: sys.exit()
            if bon[k]>=(6 if k=='burn' else 3): continue
            ex=[.8,1.1,1.4][tour%3]; s=base+tour*7+part; y=dire(P,t,ex,.75,.4,s,75); n+=1
            if len(y)<6000: continue
            m=mes(y); txt=m.split('| ')[1]; ok=nz(txt)==nz(t); bon[k]+=ok
            if ok: f=f'i/{k}_{part}_{s}_{ts.index(t)}'; sf.write(f+'.wav',y,24000); print(round(time.time()-t0),f,ex,m,flush=True)
