# ajoute la manette (API Gamepad, disposition standard Xbox) au jeu
s=open('avant-man.html').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
# affichage
R(""".touch .touches{display:none}.touch .aide{display:block}""",""".touch .touches{display:none}.touch .aide{display:block}
/* manette : ses commandes remplacent celles du clavier et de l'écran tactile dès qu'on s'en sert */
.touches.man{display:none}.pad .touches{display:none}.pad .touches.man{display:flex}.pad .aide,.pad.touch.jeu #tactile{display:none}.pad #v-g::before{content:"LB  "}.pad #v-d::after{content:"  RB"}.pad button:focus{outline:3px solid var(--sable);outline-offset:2px}#titre #pad-info{margin:0;font-size:18px;max-width:46ch;color:#ffcf8a}#titre #pad-info:empty{display:none}""")
R("""<span><b>Échap</b> pause</span></div>""","""<span><b>Échap</b> pause</span><span><b>Manette Xbox</b> appuie sur A</span></div>
  <div class="touches man"><span><b>RT</b> accélérer</span><span><b>LT</b> freiner, reculer</span><span><b>Stick gauche</b> tourner</span><span><b>A</b> boost</span><span><b>X</b> harpon</span><span><b>B</b> frein à main</span><span><b>Y</b> remise en piste</span><span><b>Menu</b> pause</span></div>""")
R("""  <div class="rang"><button class="fort" id="b-jouer">""","""  <p id="pad-info" role="status"></p>
  <div class="rang"><button class="fort" id="b-jouer">""")
R("#titre h1{font-size:clamp(64px,12.5vw,176px)","#titre h1{font-size:clamp(64px,min(12.5vw,15vh),176px)")
# réglages
R("""  voix: { volume""","""  manette: { zoneMorte: .14, courbe: 1.5, vibration: 1 }, // zoneMorte = jeu du stick au centre ; courbe > 1 = plus doux près du centre ; vibration de 0 à 1
  voix: { volume""")
# conduite
R("""this.tac = { dir: 0, f: 0, m: 0, b: 0 }; this.camP""","""this.tac = { dir: 0, f: 0, m: 0, b: 0 }; this.man = { dir: 0, gaz: 0, f: 0, m: 0, b: 0 }; this.manB = []; this.camP""")
R("""const g = T.KeyW || T.ArrowUp || this.tac.gaz, f = T.KeyS || T.ArrowDown || this.tac.f; c.gaz = f ? -1 : g || this.tactile && !this.tac.f ? 1 : 0;""","""const m = this.man, g = T.KeyW || T.ArrowUp || this.tac.gaz, f = T.KeyS || T.ArrowDown || this.tac.f; c.gaz = f || m.f ? -1 : g || this.tactile && !this.pad && !this.tac.f ? 1 : m.gaz; c.frein = f ? 1 : m.f || 1;""")
R(""" + this.tac.dir, -1, 1); c.main = !!(T.Space || this.tac.m); c.boost = !!(T.ShiftLeft || T.ShiftRight || this.tac.b);""",""" + this.tac.dir + m.dir, -1, 1); c.main = !!(T.Space || this.tac.m || m.m); c.boost = !!(T.ShiftLeft || T.ShiftRight || this.tac.b || m.b);""")
R("""max(0, vf - C.freinage * dt)""","""max(0, vf - C.freinage * (c.frein || 1) * dt)""")
for a,b in (("'touche Remise en piste' : 'R pour y retourner'","'touche Remise en piste' : 'R pour y retourner'"),("'touche Remise en piste' : 'R pour revenir'","'touche Remise en piste' : 'R pour revenir'")):
    R("(this.tactile ? "+a+")","(this.pad ? '"+('Y pour y retourner' if 'y ret' in a else 'Y pour revenir')+"' : this.tactile ? "+a+")")
R("""  pause(v) { this.lacher(true);""","""  pause(v) { this.lacher(true); this.man = { dir: 0, gaz: 0, f: 0, m: 0, b: 0 };""")
# clavier et doigts reprennent la main
R("""if (e.repeat) return; this.touches[e.code] = true;""","""if (e.repeat) return; this.modePad(false); this.touches[e.code] = true;""")
R("""addEventListener('pointerdown', e => { if (e.pointerType === 'touch') touche(); });""","""addEventListener('pointerdown', e => { if (e.pointerType === 'touch') { this.modePad(false); touche(); } });
    // le navigateur n'autorise le son qu'après un clic ou une touche : la manette seule ne suffit pas
    for (const n of ['pointerdown', 'keydown']) addEventListener(n, () => { if (this.pad || this.sonAttend) { Son.init(); this.sonAttend = false; this.infoPad(); } });
    addEventListener('gamepadconnected', () => this.infoPad()); addEventListener('gamepaddisconnected', () => { if (!this.pad) return; this.modePad(false); this.pause(true); $('pad-info').textContent = 'Manette déconnectée'; });""")
R("""  // plein écran et paysage quand""","""  /* ---------- manette ---------- */
  modePad(v) { if (!!this.pad === v) return; this.pad = v; document.body.classList.toggle('pad', v); if (!v) this.man = { dir: 0, gaz: 0, f: 0, m: 0, b: 0 }; this.infoPad(); }
  infoPad() { $('pad-info').textContent = this.padBloque ? 'Cette page bloque les manettes. Ouvre le fichier mad-world.html sur ton PC pour y jouer à la manette.' : this.pad && Son.ctx?.state !== 'running' ? 'Clique une fois dans le jeu pour activer le son : le navigateur ne le permet pas depuis la manette.' : ''; }
  vibrer(fort, doux, ms) { const k = CONFIG.manette.vibration; if (!this.pad || !k) return; try { this.gp?.vibrationActuator?.playEffect?.('dual-rumble', { duration: ms, strongMagnitude: clamp(fort * k), weakMagnitude: clamp(doux * k) })?.catch?.(() => { }); } catch { } }
  manette(dt) {
    let l; try { l = navigator.getGamepads?.() || []; } catch { if (!this.padBloque) { this.padBloque = true; this.infoPad(); } return; }
    const actif = g => g.buttons.some(b => b.pressed || b.value > .3) || g.axes.slice(0, 2).some(a => abs(a) > .35), L = [...l].filter(g => g && g.connected && g.buttons.length >= 10), g = L.find(g => g.mapping === 'standard' && actif(g)) || L.find(actif) || L.find(g => g.index === this.gp?.index); this.gp = g; if (!g) return;
    if (actif(g)) this.modePad(true); if (!this.pad) return;
    const K = CONFIG.manette, B = i => g.buttons[i]?.pressed || g.buttons[i]?.value > .5, val = i => { const b = g.buttons[i], v = b ? max(b.value, b.pressed && !b.value ? 1 : 0) : 0; return v < .06 ? 0 : v; }, av = this.manB, but = this.manB = g.buttons.map((_, i) => !!B(i)), neuf = i => but[i] && !av[i];
    const ax = g.axes[0] || 0, ay = g.axes[1] || 0, x = abs(ax) < K.zoneMorte ? 0 : sign(ax) * min(1, (abs(ax) - K.zoneMorte) / (.96 - K.zoneMorte)) ** K.courbe, e = this.etat;
    if (e !== this.manE) { this.manE = e; this.manT = 0; this.manA = true; } this.manT += dt; if (!but[0] && !but[5]) this.manA = false; // A déjà enfoncé en changeant d'écran ne compte pas
    if (e === 'course' || e === 'compte') {
      this.man = { dir: clamp(-x + (but[14] ? 1 : 0) - (but[15] ? 1 : 0), -1, 1), gaz: val(7), f: val(6), m: but[1] ? 1 : 0, b: !this.manA && (but[0] || but[5]) ? 1 : 0 };
      if (neuf(9)) return this.pause(true); if (e === 'course' && !this.sortie) { if (neuf(2) || neuf(4)) this.harpon(); if (neuf(3)) this.remettre(this.joueur); }
      const s = this.secousse, d = s - (this.manS || 0); if (d > .05) this.vibrer(.25 + s * .75, .2 + s * .5, 120 + s * 260); else if (e === 'course' && this.joueur.boost > .5 && this.t - (this.manV || 0) > .18) { this.manV = this.t; this.vibrer(.05, .28, 200); } if (this.t < (this.manV || 0)) this.manV = 0; this.manS = s; return;
    }
    // menus : croix ou stick pour se déplacer, A pour valider, B pour revenir
    const h = but[12] || ay < -.55 ? 'h' : but[13] || ay > .55 ? 'b' : but[14] || ax < -.55 ? 'g' : but[15] || ax > .55 ? 'd' : ''; if (h !== this.manH) { this.manH = h; this.manR = .4; if (h) this.viser(h); } else if (h && (this.manR -= dt) < 0) { this.manR = .14; this.viser(h); }
    if (e === 'garage') { if (neuf(4)) return this.modele(-1); if (neuf(5)) return this.modele(1); }
    if (this.manT < (e === 'fin' ? .9 : .25)) return; if (neuf(9) && e === 'pause') return this.pause(false); if (neuf(1)) { if (e === 'pause') this.pause(false); else if (e === 'garage') $('b-retour').click(); return; }
    if (neuf(0) || neuf(9)) { const s = $(e), b = !neuf(0) || !s?.contains(document.activeElement) ? s?.querySelector('.fort') : document.activeElement; b?.click(); setTimeout(() => this.infoPad(), 60); }
  }
  viser(h) { // bouton le plus proche dans la direction demandée
    const s = $(this.etat); if (!s) return; const L = [...s.querySelectorAll('button:not(:disabled)')].filter(b => b.offsetParent), a = document.activeElement; if (!L.includes(a)) { (s.querySelector('.fort') || L[0])?.focus(); return; }
    const m = b => { const r = b.getBoundingClientRect(); return { x: r.left, X: r.right, y: r.top, Y: r.bottom }; }, A = m(a), ec = (a, b, c, d) => max(0, c - b, a - d); let mieux, best = 1e9;
    for (const b of L) { if (b === a) continue; const r = m(b), v = h === 'h' || h === 'b', dist = h === 'h' ? A.y - r.Y : h === 'b' ? r.y - A.Y : h === 'g' ? A.x - r.X : r.x - A.X; if (dist < -4) continue; const tr = v ? ec(A.x, A.X, r.x, r.X) : ec(A.y, A.Y, r.y, r.Y); if (!v && tr > 0 && r.y > A.Y + 60) continue; const c = dist + tr * 2 + (v ? abs(r.x - A.x) * .02 : 0); if (c < best) { best = c; mieux = b; } }
    if (mieux) { mieux.focus(); mieux.scrollIntoView({ block: 'nearest' }); }
  }
  // plein écran et paysage quand""")
R("""if (this.etat === 'chargement' || !this.voitures.length || dt <= 0) return; this.image(""","""if (this.etat === 'chargement' || !this.voitures.length || dt <= 0) return; this.manette(min(.1, dt)); this.image(""")
open('n.html','w').write(s); print('ok',len(s))
