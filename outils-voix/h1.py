from hurle import *; import os; os.makedirs('k',exist_ok=True)
src=['harpon1_0_0_0','detruit2_0_0_0','touche_0_0_0','victoire_0_0_0','harpon1_1_201_0','harpon2_0_0_0']; z=[]
for s in src:
    y=sf.read(f'i/{s}.wav')[0]; print(s,'avant',mes(y))
    for f,ti in ((430,1.0),(480,1.4)):
        h=hurle(y,f,.7 if False else 1.15,ti); print('   ',f,ti,mes(h),flush=True)
        if f==430: z+=[h*.8,np.zeros(2400)]
r=np.concatenate(z)[:SR*10]; sf.write('h/hurle_ref.wav',r,SR); print(len(r)/SR)
