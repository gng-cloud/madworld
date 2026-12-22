import sys,itertools; from hurle import *
S=[s for s in ('l/burn_1_701','i/burn_0_0_0','i/burn_0_107_2','i/burn_0_107_0','l/burnout_0_500','l/burnout_0_522')][int(sys.argv[1])::3]
for s in S:
    y=sf.read(s+'.wav')[0]
    for ti,fo,co,k in itertools.product((.3,.6),(1.0,.96),(.15,.35),(1.3,1.7)):
        if s[0]=='l' and 'out' in s: ti*=.5
        n='o/g_'+s[2:]+f'_{ti}_{fo}_{co}_{k}'; finir([(hurle(y,430,k,ti,.2,fo,comp=co),1,0)],n,2.2,.1); m=mes(lire(n+'.mp3')); t=m.split('| ')[1].lower().strip('!. ')
        if t in('burn','burn out','burnout'): print(n,m,flush=True)
