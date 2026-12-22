import base64,re
s=open('g.html',encoding='utf8').read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
ch={'burn':['burn_0_107_2_1.5','burn_0_0_0_1.5','burn_0_107_0_2'],'harpon':['harpon1_0_0_0','harpon2_0_0_0','harpon1_1_201_0','harpon3_1_201_0'],'touche':['touche_0_0_0'],'detruit':['detruit2_0_0_0','detruit1_1_1_0'],'depart':['depart_0_0_0'],'dernier':['dernier_1_201_0'],'victoire':['victoire_0_0_0'],'epave':['epave']}
txt={'burn':'BURN!!! (déclenchement du boost)','harpon':"Hooked! Let's go! / Gotcha! Reel him in! / Hooked! Let's go! / Hooked him! Hold on tight!",'touche':'They got us! Break loose!','detruit':"Boom! Scrap metal! / Boom! Who's next?",'depart':'Go! Go! Go!','dernier':'Final lap! Go! Go! Go!','victoire':'Yeah! We own this desert!','epave':"Oh no! We're done for!"}
V="/* Voix du copilote : MP3 en base64, une ou plusieurs prises par moment. Volume et durée : CONFIG.voix */\nconst VOIX = {\n"
for k,l in ch.items():
    V+=f"  // {txt[k]}\n  {k}: ["+", ".join("'"+base64.b64encode(open(f'j/{x}.mp3','rb').read()).decode()+"'" for x in l)+"],\n"
V+="};\n"
m=re.search(r"/\* =+\n   SON : tout est synthétisé\n",s); assert m
s=s[:m.start()]+s[m.start():].replace("SON : tout est synthétisé","SON : tout est synthétisé, sauf les voix (VOIX)",1)
R("const Son = {\n",V+"const Son = {\n")
R("this.out.connect(cp).connect(c.destination);","this.fond = c.createGain(); this.out.connect(this.fond).connect(cp).connect(c.destination); this.vx = c.createGain(); this.vx.gain.value = this.coupe ? 0 : CONFIG.voix.volume; this.vx.connect(cp); this.chargerVoix();")
R("  muet(v) { this.coupe = v; if (this.ctx) this.out.gain.setTargetAtTime(v ? 0 : .8, this.ctx.currentTime, .05); },\n",
"""  muet(v) { this.coupe = v; if (this.ctx) { this.out.gain.setTargetAtTime(v ? 0 : .8, this.ctx.currentTime, .05); this.vx.gain.setTargetAtTime(v ? 0 : CONFIG.voix.volume, this.ctx.currentTime, .05); } },
  chargerVoix() { this.prises = {}; for (const k in VOIX) VOIX[k].forEach((b, i) => { this.ctx.decodeAudioData(Uint8Array.from(atob(b), c => c.charCodeAt(0)).buffer).then(d => { (this.prises[k] ||= [])[i] = d; }).catch(() => { }); }); },
  // une seule voix à la fois : la plus importante coupe l'autre, et le reste du son baisse pendant qu'elle parle
  dire(k, prio = 1, delai = 0) {
    const P = this.prises?.[k]?.filter(Boolean); if (!P?.length || this.coupe || !CONFIG.voix.volume) return false; const c = this.ctx, t = c.currentTime, e = this.parle; if (e && t < e.fin) { if (prio <= e.prio) return false; try { e.s.stop(t + .03); } catch { } }
    const D = this.derniere ||= {}; let i = floor(Math.random() * P.length); if (P.length > 1 && i === D[k]) i = (i + 1) % P.length; D[k] = i;
    const s = c.createBufferSource(); s.buffer = P[i]; s.playbackRate.value = .97 + Math.random() * .07; s.connect(this.vx); s.start(t + delai); const fin = t + delai + P[i].duration / s.playbackRate.value; this.parle = { s, prio, fin }; const g = this.fond.gain; g.cancelScheduledValues(t); g.setTargetAtTime(CONFIG.voix.attenuation, t, .04); g.setTargetAtTime(1, fin - .3, .15); return true;
  },
""")
R("harpon() { this.coup(900, 120, .18, .2, .3, undefined, 5000); },","harpon() { this.coup(900, 120, .18, .2, .3, undefined, 5000); }, accroche() { const t = this.ctx?.currentTime; this.metal(14); this.coup(240, 620, .45, .16, 0, t + .04); this.coup(363, 930, .3, .08, 0, t + .06); },")
R("this.jeu.impact(o.p.x, o.p.y + .9, o.p.z, 9, o); if (o.joueur)","this.jeu.impact(o.p.x, o.p.y + .9, o.p.z, 9, o); if (this.joueur) { Son.accroche(); Son.dire('harpon', 1, .28); } if (o.joueur) Son.dire('touche'); if (o.joueur)")
R("this.message('Fonce !', 1, true); Son.bip(660);","this.message('Fonce !', 1, true); Son.bip(660); Son.dire('depart');")
R("'Tour ' + (v.tour + 1), 1.8); Son.bip(660);","'Tour ' + (v.tour + 1), 1.8); Son.bip(660); if (v.tour === CONFIG.tours - 1) Son.dire('dernier', 2);")
R("this.kills++; this.message(v.nom + ' détruit', 1.7);","this.kills++; this.message(v.nom + ' détruit', 1.7); Son.dire('detruit', 2);")
R("this.sortie = { t: 2.6, motif };","this.sortie = { t: 2.6, motif }; if (motif === 'mort') Son.dire('epave', 3); else if (motif === 'seul' || this.joueur.fini === 1) Son.dire('victoire', 3);")
R("  ameliorations: { moteur:","  voix: { volume: 1.45, burnPause: 4, attenuation: .2 }, // volume 0 = pas de voix ; burnPause = secondes entre deux BURN ; attenuation = niveau du reste du son pendant qu'elles parlent\n  ameliorations: { moteur:")
R("const veut = c.boost && c.gaz > 0 && !sec && this.sol && vf > 4;","const veut = c.boost && c.gaz > 0 && !sec && this.sol && vf > 4; if (this.joueur) this.jeu.burn(veut, this.boost);")
R("  portePassee() {","  // cri au déclenchement du boost ; s'il tombe pendant une autre voix, il attend tant que le boost dure\n  burn(veut, b) { if (!veut || this.sortie) { this.burnOn = false; if (b < .1) this.burnDu = false; return; } if (!this.burnOn) { this.burnOn = true; if (b < .3) { Son.allumage(); this.burnDu = this.t - this.dBurn > CONFIG.voix.burnPause; } } if (this.burnDu && Son.dire('burn', 1, .14)) { this.burnDu = false; this.dBurn = this.t; } }\n  portePassee() {")
R("this.arrives = 0; this.classement = [];","this.arrives = 0; this.dBurn = -9; this.burnDu = this.burnOn = false; this.classement = [];")
R(" accroche() {"," allumage() { this.coup(70, 190, .5, .35, .5, undefined, 7000); }, accroche() {")
open('n.html','w',encoding='utf8').write(s); print(len(s))
