from cri import *; from kokoro_onnx import Kokoro; k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin')
import sherpa_onnx
exec(open('asr.py').read().split('for f in')[0])
def ec(f):
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f+'.mp3','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32); a=np.pad(a,(3000,8000)); q=r.create_stream(); q.accept_waveform(16000,a); r.decode_stream(q); return q.result.text
F='am_fenrir'; a,b=tts(k,'Burn!!!',F,.7),tts(k,'Burn!!!',F,.9); K=dict(formant=1.02)
bas=cri(a,peak=300,fin=3,bril=.5,seed=5,**K)
for n,c in {'burn1':[(cri(a,peak=360,fin=3,bril=.5,**K),1,0),(bas,.3,.02)],'burn2':[(cri(a,peak=360,fin=3,bril=.85,**K),1,0),(bas,.25,.03)],'burn3':[(cri(b,peak=360,fin=2,bril=.85,**K),1,0)]}.items():
    sortie(c,'e/'+n,2.6,.12); print(n,ec('e/'+n))
for v in ('am_eric','am_michael','am_puck',F):
    for br in (.6,1):
        f=f'e/d1_{v[3:]}_{br}'; sortie([(cri(tts(k,'Boom! Scrap metal!!!',v,1.0),peak=350,fin=2,etire=1.2,bril=br),1,0)],f,2.6,.12); print(f,ec(f))
