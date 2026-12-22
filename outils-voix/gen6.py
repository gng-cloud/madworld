import sys,itertools; from cri import *; from kokoro_onnx import Kokoro; k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin'); os.makedirs('f',exist_ok=True)
import sherpa_onnx
exec(open('asr.py').read().split('for f in')[0])
from collections import Counter
tot=Counter()
for v in ('am_fenrir','am_eric','am_michael','am_puck'):
  for sp in (.7,.9):
    x=tts(k,'Burn!!!',v,sp)
    for fo,br,fin,pk in itertools.product((.95,1.02),(.5,.85),(2.0,3.0),(310,360)):
        f=f'f/{v[3:]}_{sp}_{fo}_{br}_{fin}_{pk}'; y=cri(x,peak=pk,fin=fin,formant=fo,bril=br); sortie([(y,1,0)],f,2.6,.12)
        a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f+'.mp3','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32); a=np.pad(a,(3000,8000)); q=r.create_stream(); q.accept_waveform(16000,a); r.decode_stream(q); t=q.result.text.strip()
        ok=t.lower().strip('!. ')=='burn'
        for key in ((v,sp),('fo',fo),('br',br),('fin',fin),('pk',pk)): tot[key]+=ok
        if ok: print(f,t,round(len(a)/16000-.69,2))
print(tot)
