import numpy as np, onnxruntime as ort, soundfile as sf
from tokenizers import Tokenizer
o=ort.SessionOptions(); o.intra_op_num_threads=int(__import__("os").environ.get("NT","1")); o.log_severity_level=3
S=lambda n: ort.InferenceSession(f'cb/onnx/{n}.onnx',o)
enc,emb,lm,dec=S('speech_encoder'),S('embed_tokens'),S('language_model_q4'),S('conditional_decoder'); tok=Tokenizer.from_file('cb/tokenizer.json')
def prompt(a): return enc.run(None,{'audio_values':a.astype(np.float32)[None]})
def dire(P,text,ex=1.0,temp=.8,cfg=.4,seed=0,maxi=110,topp=.95):
    rng=np.random.default_rng(seed); cond,pt,xv,pf=P; ids=np.array([tok.encode(text).ids],np.int64); pos=np.where(ids>=6561,0,np.arange(ids.shape[1])[None]-1); x=np.array([ex],np.float32)
    e=emb.run(None,{'input_ids':ids,'position_ids':pos,'exaggeration':x})[0]; un=e.copy(); T=ids[0]<6561; un[0][T]=0
    e=np.concatenate([np.concatenate([cond,e],1),np.concatenate([cond,un],1)],0) if cfg else np.concatenate([cond,e],1); n=e.shape[0]
    past={f'past_key_values.{l}.{k}':np.zeros([n,16,0,64],np.float32) for l in range(30) for k in ('key','value')}; am=np.ones(e.shape[:2],np.int64); out=[]
    for i in range(maxi):
        r=lm.run(None,dict(inputs_embeds=e,attention_mask=am,**past)); L=r[0][:,-1]; g=L[0]+cfg*(L[0]-L[1]) if cfg else L[0]
        for t in set(out): g[t]=g[t]*1.2 if g[t]<0 else g[t]/1.2
        p=np.exp((g-g.max())/temp); p/=p.sum(); s=np.argsort(-p); c=np.cumsum(p[s]); s=s[:np.searchsorted(c,topp)+1]; t=int(rng.choice(s,p=p[s]/p[s].sum()))
        if t==6562: break
        out.append(t); past=dict(zip(past,r[1:])); e=emb.run(None,{'input_ids':np.array([[t]]),'position_ids':np.array([[i+1]]),'exaggeration':x})[0]; e=np.repeat(e,n,0); am=np.concatenate([am,np.ones((n,1),np.int64)],1)
    st=np.array([[t for t in out if t<6561]],np.int64); return dec.run(None,{'speech_tokens':np.concatenate([pt,st],1),'speaker_embeddings':xv,'speaker_features':pf})[0].squeeze().astype(np.float64)
