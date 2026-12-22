import sys; from hurle import *
def go():
    y=sf.read('i/depart_0_0_0.wav')[0]; e=np.sqrt(np.convolve(y**2,np.ones(480)/480,'same')); a=e>e.max()*.12; d=np.where(np.diff(a.astype(int))==1)[0]; f=np.where(np.diff(a.astype(int))==-1)[0]; print('segments',[(round(x/SR,2),round(z/SR,2)) for x,z in zip(d,f)]); return y,d
def un(n,src,f,ti,k,gang=None,drive=2.4):
    y=src if isinstance(src,np.ndarray) else sf.read(src)[0]; h=hurle(y,f,k,ti); c=[(h,1,0)]
    if gang: c+=[(hurle(y,gang,k,ti,formant=.96,seed=4),.3,.018)]
    finir(c,'o/'+n,drive); print(n,f,ti,k,gang,mes(lire('o/'+n+'.mp3')),flush=True)
part=int(sys.argv[1])
if part==0:
    y,d=go(); g=y[max(0,d[-1]-900):]
    for i,(f,k) in enumerate(((430,1.5),(460,2),(400,2.4))): un(f'go{i}',g,f,.8,k,340 if i==2 else None)
    for a,ti in (('engine_0_500',.3),('engine_0_533',1.0),('engine_0_544',.3)): un(a,f'l/{a}.wav',440,ti,1.25); un(a+'g',f'l/{a}.wav',440,ti,1.25,350)
    for a in ('burn_1_701',): un(a,f'l/{a}.wav',430,.7,1.9); un(a+'b',f'l/{a}.wav',460,.5,2.3)
    for a in ('burn_0_0_0','burn_0_107_2','burn_0_107_0'): un(a,f'i/{a}.wav',440,.6,1.6)
if part==1:
    for a,ti in (('check_1_701',1.0),('check_0_522',.3),('check_1_712',.5),('check_0_544',.6),('burnout_0_500',.3),('burnout_0_522',.4)): un(a,f'l/{a}.wav',450,ti,1.3)
    for a,ti in (('harpon_1_701',1.0),('harpon_1_712',.5),('harpon_1_723',1.0)): un(a,f'l/{a}.wav',440,ti,1.2)
    for a in ('harpon1_0_0_0','harpon2_0_0_0','harpon3_1_201_0','touche_0_0_0','detruit2_0_0_0','detruit1_1_1_0','dernier_1_201_0','victoire_0_0_0','epave_0_307_0'): un(a,f'i/{a}.wav',430,.9,1.1)
