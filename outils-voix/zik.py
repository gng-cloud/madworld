import base64
s=open('avant-musique.html',encoding='utf8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
R("  voix: { volume:","  musique: { volume: .55, menu: .22, attenuation: .28, debut: 41.78794, fin: 118.6629 }, // volume en course et dans les menus ; attenuation = niveau pendant les cris ; debut/fin de la boucle en secondes, calés sur la mesure\n  voix: { volume:")
R("this.vx.connect(cp); this.chargerVoix();","this.vx.connect(cp); this.chargerVoix();\n    // musique : filtre (étouffée dans les menus), niveau, puis baisse pendant les cris\n    this.mf = c.createBiquadFilter(); this.mf.type = 'lowpass'; this.mf.frequency.value = 700; this.mv = c.createGain(); this.mv.gain.value = 0; this.mb = c.createGain(); this.mf.connect(this.mv).connect(this.mb).connect(cp); this.chargerMusique();")
R("  chargerVoix() {","""  chargerMusique() { const e = document.getElementById('musique'); if (!e) return; this.ctx.decodeAudioData(Uint8Array.from(atob(e.textContent.trim()), c => c.charCodeAt(0)).buffer).then(d => { this.morceau = d; e.remove(); this.jouerMusique(); }).catch(() => { }); },
  jouerMusique() { if (!this.morceau) return; const c = this.ctx, M = CONFIG.musique; try { this.ms?.stop(); } catch { } const s = this.ms = c.createBufferSource(); s.buffer = this.morceau; s.loop = true; s.loopStart = M.debut; s.loopEnd = M.fin; s.connect(this.mf); s.start(); },
  // appelée à chaque image ; sans musique (coupée ou pas encore chargée), les percussions prennent le relais
  musique(course, percu) { if (!this.ctx) return; const M = CONFIG.musique, on = this.morceau && !this.sansMusique, t = this.ctx.currentTime; this.mv.gain.setTargetAtTime(on && !this.coupe ? course ? M.volume : M.menu : 0, t, .15); this.mf.frequency.setTargetAtTime(course ? 19000 : 700, t, .2); this.tambours(percu && !on); },
  chargerVoix() {""")
R("g.setTargetAtTime(1, fin - .3, .15); return true;","g.setTargetAtTime(1, fin - .3, .15); const h = this.mb.gain; h.cancelScheduledValues(t); h.setTargetAtTime(CONFIG.musique.attenuation, t, .04); h.setTargetAtTime(1, fin - .3, .15); return true;")
R("Son.tambours(this.etat === 'course' && !this.sortie);","Son.musique((this.etat === 'course' || this.etat === 'compte') && !this.sortie, this.etat === 'course' && !this.sortie);")
R("this.ecran('compte'); this.message(COURSES[no].nom, 2.2);","this.ecran('compte'); Son.jouerMusique(); this.message(COURSES[no].nom, 2.2);")
R('<button class="b-son"></button>','<button class="b-son"></button><button class="b-mus"></button>',2)
R("  boutons() {","  musique() { this.sauve.musique = this.sauve.musique === false; Son.sansMusique = !this.sauve.musique; this.enregistrer(); this.boutons(); }\n  boutons() { for (const b of document.querySelectorAll('.b-mus')) b.textContent = this.sauve.musique === false ? 'Remettre la musique' : 'Couper la musique';")
R("Son.coupe = !this.sauve.son;","Son.coupe = !this.sauve.son; Son.sansMusique = this.sauve.musique === false;")
R("for (const b of document.querySelectorAll('.b-son')) b.addEventListener('click', () => { Son.init(); this.son(); });","for (const b of document.querySelectorAll('.b-son')) b.addEventListener('click', () => { Son.init(); this.son(); }); for (const b of document.querySelectorAll('.b-mus')) b.addEventListener('click', () => { Son.init(); this.musique(); });")
R("document.addEventListener('visibilitychange', () => document.hidden && this.pause(true));","document.addEventListener('visibilitychange', () => { if (document.hidden) { this.pause(true); Son.ctx?.suspend(); } else Son.ctx?.resume(); });")
R('<div id="options" hidden></div>','<div id="options" hidden></div>\n<!-- Musique : « Speed Race », fichier fourni par Gilbert comme libre de droits. MP3 en base64, réglages dans CONFIG.musique -->\n<script type="text/plain" id="musique">'+base64.b64encode(open('musique.mp3','rb').read()).decode()+'</script>')
open('n.html','w',encoding='utf8').write(s); print(len(s)/1e6,'Mo')
