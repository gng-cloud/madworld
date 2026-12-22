import base64,re
s=open('avant-hurle.html',encoding='utf8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
ch={'moteurs':['engine_0_533g','engine_0_500'],'depart':['go2'],'check':['check_1_701','check_0_522','check_0_544'],'burn':['g_burn_0_107_2_0.6_1.0_0.15_1.7','g_burnout_0_522_0.15_1.0_0.35_1.7','g_burn_0_0_0_0.6_1.0_0.15_1.7'],'harpon':['harpon_1_712','harpon_1_701','harpon3_1_201_0','harpon1_0_0_0'],'touche':['touche_0_0_0'],'detruit':['detruit2_0_0_0'],'dernier':['dernier_1_201_0'],'victoire':['victoire_0_0_0'],'epave':['epave_0_307_0']}
txt={'moteurs':'Start your engine!','depart':'GO!','check':'Check point! (à chaque porte)','burn':'BURN! / BURN OUT! / BURN! (boost)','harpon':"Hooked! Let's go! (3 prises) / Hooked him! Hold on tight!",'touche':'They got us! Break loose!','detruit':"Boom! Who's next?",'dernier':'Final lap! Go! Go! Go!','victoire':'Yeah! We own this desert!','epave':"Oh no! We're done for!"}
i=s.index('const VOIX = {'); j=s.index('\n};\n',i)+4
s=s[:i]+'const VOIX = {\n'+''.join(f"  // {txt[k]}\n  {k}: ["+', '.join("'"+base64.b64encode(open(f'o/{x}.mp3','rb').read()).decode()+"'" for x in l)+'],\n' for k,l in ch.items())+'};\n'+s[j:]
# voix
R("dire(k, prio = 1, delai = 0) {","dire(k, prio = 1, delai = 0, attente = 0) {")
R("if (prio <= e.prio) return false; try { e.s.stop(t + .03); } catch { } }","if (prio > e.prio) { try { e.s.stop(t + .03); } catch { } } else if (e.fin - t < attente) delai = e.fin - t; else return false; }")
R("  // une seule voix à la fois :","  // attente : si une voix aussi importante parle, passer juste après elle quand elle finit dans ce délai (en secondes)\n  // une seule voix à la fois :")
R("Son.jouerMusique(); this.message(COURSES[no].nom, 2.2);","Son.jouerMusique(); Son.dire('moteurs', 2, .35); this.message(COURSES[no].nom, 2.2);")
R("Son.dire('depart');","Son.dire('depart', 3);")
R("portePassee() { Son.objet(520); this.message('Porte ' + ","portePassee() { Son.objet(520); Son.dire('check', 2, 0, 1.6); this.message('Check point ' + ")
# difficulté
R("  musique: { volume:","""  // multiplicateurs par niveau : vitesse et agressivité des adversaires, dégâts subis par le joueur, consommation, ferraille gagnée
  difficulte: {
    facile:    { vitesse: 0.93, agressivite: 0.6, degats: 0.6,  essence: 0.8, gains: 1 },
    normal:    { vitesse: 1,    agressivite: 1,   degats: 1,    essence: 1,   gains: 1 },
    difficile: { vitesse: 1.06, agressivite: 1.4, degats: 1.35, essence: 1.1, gains: 1.5 },
  },
  musique: { volume:""")
DIFF='<div class="rang diff"><span>Difficulté</span><button data-n="facile">Facile</button><button data-n="normal">Normal</button><button data-n="difficile">Difficile</button></div>'
i=s.index('<div class="rang qual">'); s=s[:i]+DIFF+'\n  '+s[i:]
R('<div id="g-am"></div>',DIFF+'<div id="g-am"></div>')
R(".qual button[aria-pressed=true]{",".qual button[aria-pressed=true],.diff button[aria-pressed=true]{")
R("  boutons() {","  niveau() { return CONFIG.difficulte[this.sauve.diff] || CONFIG.difficulte.normal; }\n  boutons() { for (const b of document.querySelectorAll('[data-n]')) b.setAttribute('aria-pressed', b.dataset.n === (CONFIG.difficulte[this.sauve.diff] ? this.sauve.diff : 'normal'));")
R("for (const s of document.querySelectorAll('.qual'))","for (const s of document.querySelectorAll('.diff')) s.addEventListener('click', e => { const n = e.target.dataset?.n; if (!n) return; this.sauve.diff = n; this.enregistrer(); this.boutons(); }); for (const s of document.querySelectorAll('.qual'))")
R("const n = CONFIG.ia[no], ids","const D = this.nv = this.niveau(), n = { ...CONFIG.ia[no], vitesse: CONFIG.ia[no].vitesse * D.vitesse, agressivite: CONFIG.ia[no].agressivite * D.agressivite }, ids")
R("Q.subisParJoueur[this.jeu.monde.no] :","Q.subisParJoueur[this.jeu.monde.no] * this.jeu.nv.degats :")
R("tot = gc + gk + this.butin;","bonus = Math.round((gc + gk) * (this.nv.gains - 1)), tot = gc + gk + bonus + this.butin;")
R("['Ramassé', this.butin],","['Ramassé', this.butin], ...(bonus ? [['Bonus difficile', bonus]] : []),")
R("(abs(c.gaz) > 0 ? 1 : .25) * dt);","(abs(c.gaz) > 0 ? 1 : .25) * (this.joueur ? J.nv.essence : 1) * dt);")
open('n.html','w',encoding='utf8').write(s)
