import re
s=open('voix-v3.html',encoding='utf8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
R('initial-scale=1,maximum-scale=1"','initial-scale=1,maximum-scale=1,viewport-fit=cover"')
R("-webkit-user-select:none;touch-action:none}","-webkit-user-select:none;-webkit-touch-callout:none;-webkit-tap-highlight-color:transparent;overscroll-behavior:none;touch-action:none}")
R("--brun:#2a1a11}","--brun:#2a1a11;--sg:env(safe-area-inset-left,0px);--sd:env(safe-area-inset-right,0px);--sh:env(safe-area-inset-top,0px);--sb:env(safe-area-inset-bottom,0px)}")
R("justify-content:flex-end;padding:clamp(20px,5vw,72px)","justify-content:safe flex-end;padding:clamp(20px,5vw,72px)")
i=s.index("#tactile{display:none}"); j=s.index("@media(max-height:620px) and (min-width:821px)")
s=s[:i]+"""#tactile,.aide{display:none}.touch.jeu #tactile{display:block}.touch.jeu #b-pause{display:block}
/* commandes tactiles : transparentes, posées sur l'image */
#tactile{--b:clamp(56px,19vmin,82px);inset:0}#tactile button,#volant,.touch #b-pause{position:absolute;pointer-events:auto;touch-action:none;padding:0;border:2px solid rgba(255,240,208,.42);background:rgba(255,240,208,.09);color:rgba(255,244,220,.88);text-shadow:0 1px 5px rgba(20,8,2,.9)}
#tactile button{width:var(--b);height:var(--b);border-radius:50%;font-size:15px;line-height:1}#tactile button.on,#volant.on{background:rgba(255,240,208,.26);border-color:rgba(255,240,208,.8)}
#tactile [data-t=b]{width:calc(var(--b)*1.35);height:calc(var(--b)*1.35);right:calc(14px + var(--sd));bottom:calc(14px + var(--sb));font-size:19px;border-color:rgba(255,169,58,.75);background:rgba(255,169,58,.12)}#tactile [data-t=b].on{background:rgba(255,169,58,.36)}
#tactile [data-t=h]{right:calc(20px + var(--sd));bottom:calc(24px + var(--b)*1.35 + var(--sb))}#tactile [data-t=h].pret{border-color:#7fd0cf;background:rgba(127,208,207,.2)}
#tactile [data-t=f]{right:calc(26px + var(--b)*1.35 + var(--sd));bottom:calc(14px + var(--sb))}#tactile [data-t=m]{right:calc(20px + var(--b)*1.2 + var(--sd));bottom:calc(20px + var(--b)*1.12 + var(--sb))}
#volant{left:calc(14px + var(--sg));bottom:calc(14px + var(--sb));width:calc(var(--b)*2.7);height:calc(var(--b)*1.35);border-radius:calc(var(--b)*.7)}#volant::before,#volant::after{content:"";position:absolute;top:50%;width:14px;height:14px;margin-top:-9px;border:solid rgba(255,244,220,.8);border-width:4px 0 0 4px}#volant::before{left:20px;transform:rotate(-45deg)}#volant::after{right:20px;transform:rotate(135deg)}
#volant i{position:absolute;left:50%;top:50%;width:calc(var(--b)*.8);height:calc(var(--b)*.8);margin:calc(var(--b)*-.4);border-radius:50%;background:rgba(255,240,208,.24);border:2px solid rgba(255,240,208,.55)}
.touch .touches{display:none}.touch .aide{display:block}
.touch #h-hg{left:calc(14px + var(--sg));top:calc(8px + var(--sh))}.touch #h-hg .st{font-size:50px}.touch #h-sur{font-size:26px}.touch #h-hg p{font-size:16px;line-height:1.2}
.touch #h-bg{left:calc(136px + var(--sg));top:calc(14px + var(--sh));bottom:auto;width:128px;font-size:13px;gap:2px;line-height:1.15}.touch #h-bg .jauge{height:9px}
.touch #mini{right:calc(8px + var(--sd));top:calc(6px + var(--sh));width:104px;height:104px}.touch #b-pause{right:calc(122px + var(--sd));top:calc(10px + var(--sh));min-height:44px;padding:0 14px;border-radius:22px;font-size:15px}
.touch #tactile [data-t=r]{width:auto;height:44px;border-radius:22px;padding:0 14px;right:calc(122px + var(--sd));top:calc(62px + var(--sh))}
.touch #h-bd{left:0;right:0;margin:auto;bottom:calc(8px + var(--sb));width:136px;text-align:center;font-size:14px;line-height:1.1}.touch #h-kmh{font-size:44px}.touch #h-bd small{font-size:15px}.touch #h-bd .jauge{height:12px}.touch #alerte{bottom:36%;font-size:20px}.touch #msg{top:27%}.touch #msg.gros{font-size:clamp(70px,24vmin,150px)}
.touch .ecran{padding-left:max(16px,var(--sg));padding-right:max(16px,var(--sd));padding-bottom:max(16px,var(--sb));padding-top:max(16px,var(--sh))}.touch #garage{padding:0}.touch #g-pan{padding-right:calc(20px + var(--sd))}.touch #v-choix{left:calc(16px + var(--sg))}
@media(max-height:360px) and (orientation:landscape){.touch #mini{width:84px;height:84px}.touch #b-pause,.touch #tactile [data-t=r]{right:calc(100px + var(--sd))}}
@media(orientation:portrait){#tactile{--b:clamp(50px,15.5vmin,82px)}#volant{width:calc(var(--b)*2.4)}#tactile button{font-size:14px}.touch #h-bd{bottom:calc(28px + 15.5vmin*2.6 + var(--sb))}.touch #h-bg{left:calc(14px + var(--sg));top:calc(112px + var(--sh))}}
@media(orientation:landscape){.touch .tourne{display:none}}
@media(max-width:820px) and (orientation:portrait){#g-pan{top:auto;height:56%;padding:14px 16px;gap:10px;width:100%}#g-pan h2{font-size:26px}#v-choix{bottom:auto;top:12px}#v-choix h2{font-size:42px}#v-stats{display:none}#g-pan>.rang:last-child{position:sticky;bottom:-14px;background:#1c120c;padding:8px 0 14px;margin-bottom:-14px}}
@media(max-height:480px) and (orientation:landscape){#titre{gap:12px}#titre h1{white-space:nowrap;font-size:clamp(44px,17vh,72px)}#titre h1 br{display:none}#titre h1 span{margin-left:.22em}#titre p{font-size:17px;max-width:46ch}.fort{font-size:20px;padding:10px 22px}#g-pan{width:min(400px,50%);padding:10px 16px;gap:8px}#g-pan h2{font-size:26px}#g-txt{display:none}#g-am button{padding:5px 12px;min-height:46px}#g-am small{display:none}#v-stats{display:none}#v-choix h2{font-size:42px}#g-pan>.rang:last-child{position:sticky;bottom:-10px;background:#1c120c;padding:8px 0 10px;margin:auto 0 -10px}.boite{padding:16px 20px;gap:10px}.boite h2{font-size:36px}.boite p,#f-liste{font-size:16px}#f-liste li{padding:2px 10px}}
"""+s[j:]
s=re.sub(r'<div id="tactile" style="inset:0">.*?</div>','<div id="tactile"><div id="volant" aria-label="Direction"><i></i></div><button data-t="b">Boost</button><button data-t="f">Frein</button><button data-t="h">Harpon</button><button data-t="m">Dérape</button><button data-t="r">Remise en piste</button></div>',s,count=1)
R('<b>Échap</b> pause</span></div>','<b>Échap</b> pause</span></div>\n  <p class="aide">Pouce gauche : direction. Pouce droit : boost, harpon, frein. La voiture accélère toute seule.<span class="tourne"> Tourne ton téléphone pour mieux voir la piste.</span></p>')
R('<h1>Dernier<br>Bidon</h1>','<h1>Dernier<br><span>Bidon</span></h1>')
# entrées
R("this.tac = { g: 0, d: 0, f: 0, m: 0, b: 0 };","this.tac = { dir: 0, f: 0, m: 0, b: 0 };")
R("(T.KeyA || T.ArrowLeft || this.tac.g ? 1 : 0) - (T.KeyD || T.ArrowRight || this.tac.d ? 1 : 0);","clamp((T.KeyA || T.ArrowLeft ? 1 : 0) - (T.KeyD || T.ArrowRight ? 1 : 0) + this.tac.dir, -1, 1);")
i=s.index("    const t = $('tactile'); const f = (e, v) =>"); j=s.index("this.boutons();\n  }\n",i)
s=s[:i]+"""    // tactile : le volant est progressif, chaque doigt est suivi séparément
    const t = $('tactile'), vo = $('volant'), rond = vo.firstElementChild, tourner = e => { const r = vo.getBoundingClientRect(), x = clamp((e.clientX - r.left - r.width / 2) / (r.width * .36), -1, 1); this.tac.dir = abs(x) < .08 ? 0 : -sign(x) * abs(x) ** 1.3; rond.style.transform = `translateX(${x * r.width * .3}px)`; };
    t.addEventListener('pointerdown', e => { const b = e.target.closest('#volant,[data-t]'); if (!b) return; e.preventDefault(); b.setPointerCapture?.(e.pointerId); b.classList.add('on'); if (b === vo) { this.doigt = e.pointerId; return tourner(e); } const k = b.dataset.t; if (this.etat === 'course' && !this.sortie) { if (k === 'h') return this.harpon(); if (k === 'r') return this.remettre(this.joueur); } if (k in this.tac) this.tac[k] = 1; });
    t.addEventListener('pointermove', e => { if (e.pointerId === this.doigt) tourner(e); });
    for (const n of ['pointerup', 'pointercancel']) t.addEventListener(n, e => { if (e.pointerId === this.doigt) return this.lacher(); const b = e.target.closest('[data-t]'); if (!b) return; b.classList.remove('on'); if (b.dataset.t in this.tac) this.tac[b.dataset.t] = 0; });
    t.addEventListener('touchstart', e => e.cancelable && e.preventDefault(), { passive: false }); t.addEventListener('contextmenu', e => e.preventDefault());
    const touche = () => { if (!this.tactile) { this.tactile = true; document.body.classList.add('touch'); } }; if (matchMedia('(pointer:coarse)').matches) touche(); addEventListener('pointerdown', e => { if (e.pointerType === 'touch') touche(); });
    addEventListener('orientationchange', () => setTimeout(() => this.taille(), 350)); """+s[j:]
R("  rejouable() {","""  lacher(tout) { this.doigt = null; this.tac.dir = 0; $('volant').classList.remove('on'); $('volant').firstElementChild.style.transform = ''; if (tout) { this.tac.f = this.tac.m = this.tac.b = 0; for (const b of document.querySelectorAll('#tactile .on')) b.classList.remove('on'); } }
  // plein écran et paysage quand le téléphone le permet (Android ; Safari sur iPhone refuse)
  async pleinEcran() { if (!this.tactile || document.fullscreenElement) return; try { await document.documentElement.requestFullscreen?.({ navigationUI: 'hide' }); await screen.orientation?.lock?.('landscape'); } catch { } }
  rejouable() {""")
R("clic('b-course', () => this.course());","clic('b-course', () => { this.pleinEcran(); this.course(); });")
R("  pause(v) {","  pause(v) { this.lacher(true);")
R("r = min(devicePixelRatio || 1, this.Q.ratio) * this.ech;","r = min(devicePixelRatio || 1, this.tactile ? max(1.2, this.Q.ratio) : this.Q.ratio) * this.ech;")
i=s.index("  hud(dt) {"); s=s[:i]+"  hud(dt) { if (this.tactile) this.bHar ||= document.querySelector('[data-t=h]'), this.bHar.classList.toggle('pret', this.joueur.recharge <= 0);"+s[i+len("  hud(dt) {"):]
R("'Porte manquée : R pour y retourner'","'Porte manquée : ' + (this.tactile ? 'touche Remise en piste' : 'R pour y retourner')")
R("'Hors piste : R pour revenir'","'Hors piste : ' + (this.tactile ? 'touche Remise en piste' : 'R pour revenir')")
open('n.html','w',encoding='utf8').write(s)
