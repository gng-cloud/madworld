from cri import *; from kokoro_onnx import Kokoro; k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin')
T=["Hooked! Let's go!!!","Come on! Come on! Faster!!!","Yeah! That's what I'm talking about!!!","Boom! Who's next?!","Go! Go! Go!!!"]
for v in ('am_fenrir','am_eric'):
  for pk in (270,350):
    z=[]
    for i,t in enumerate(T): z+= [cri(tts(k,t,v,1.05),peak=pk,fin=1.7,etire=1.15,rauque=.15,bril=.6,seed=i)*.8,np.zeros(int(.15*SR))]
    y=np.concatenate(z)[:SR*10]; sf.write(f'h/p_{v[3:]}_{pk}.wav',y,SR); print(v,pk,len(y)/SR)
