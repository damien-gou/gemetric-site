(function(){
  // Ferme le menu déroulant quand on clique ailleurs
  document.addEventListener('click',function(e){
    document.querySelectorAll('details.dd[open],details.menu-btn[open]').forEach(function(d){ if(!d.contains(e.target)) d.removeAttribute('open'); });
  });
  // Échap ferme le menu ouvert et rend le focus à son bouton ; quitter le menu au clavier le ferme aussi
  document.addEventListener('keydown',function(e){
    if(e.key!=='Escape') return;
    document.querySelectorAll('details.dd[open],details.menu-btn[open]').forEach(function(d){ d.removeAttribute('open'); var s=d.querySelector('summary'); if(s) s.focus(); });
  });
  // Menu Services : s'ouvre au survol de la souris ; au doigt et au clavier, il reste au clic
  var dd=document.querySelector('details.dd');
  if(dd){
    var ddSum=dd.querySelector('summary'), ddTimer, ddMouse=false, ddPointer='';
    dd.addEventListener('pointerenter',function(e){
      if(e.pointerType!=='mouse') return;
      clearTimeout(ddTimer);
      if(!dd.open) ddTimer=setTimeout(function(){ ddMouse=true; dd.open=true; },80);
    });
    dd.addEventListener('pointerleave',function(e){
      if(e.pointerType!=='mouse') return;
      clearTimeout(ddTimer);
      // Ouvert au clavier, ou focus dans la liste : la souris ne le referme pas
      ddTimer=setTimeout(function(){
        var a=document.activeElement;
        if(ddMouse && !(a!==ddSum && dd.contains(a))) dd.open=false;
      },220);
    });
    ddSum.addEventListener('pointerdown',function(e){ ddPointer=e.pointerType; });
    // Un clic de souris ne doit pas refermer ce que le survol vient d'ouvrir (detail vaut 0 au clavier)
    ddSum.addEventListener('click',function(e){
      if(!e.detail || ddPointer!=='mouse') return;
      e.preventDefault(); clearTimeout(ddTimer); ddMouse=true; dd.open=true;
    });
    dd.addEventListener('toggle',function(){ if(!dd.open) ddMouse=false; });
    window.addEventListener('pageshow',function(e){ if(e.persisted) dd.open=false; });
  }
  // Menu mobile : fige la page pendant l'ouverture
  var mb=document.querySelector('details.menu-btn');
  if(mb) mb.addEventListener('toggle',function(){ document.documentElement.classList.toggle('menu-open', mb.open); });
  // Lien vers le formulaire de la page : le menu se referme avant le défilement
  if(mb) mb.addEventListener('click',function(e){ if(e.target.closest('a[href^="#"]')){ mb.open=false; document.documentElement.classList.remove('menu-open'); } });
  document.querySelectorAll('details.dd,details.menu-btn').forEach(function(d){
    d.addEventListener('focusout',function(e){ if(d.open && e.relatedTarget && !d.contains(e.relatedTarget)) d.removeAttribute('open'); });
  });

  // Besoin du formulaire : pré-coché depuis l'ancre (contact.html#bornage-terrain-nice) ;
  // « Je ne sais pas encore » (data-solo) et les autres choix s'excluent
  var besoins=Array.prototype.slice.call(document.querySelectorAll('input[name="service[]"]'));
  var ancre=location.hash.slice(1);
  besoins.forEach(function(c){
    if(ancre && (c.dataset.keys||'').split(' ').indexOf(ancre)>-1) c.checked=true;
    c.addEventListener('change',function(){
      if(!c.checked) return;
      var solo=c.hasAttribute('data-solo');
      besoins.forEach(function(o){ if(o!==c && (solo || o.hasAttribute('data-solo'))) o.checked=false; });
    });
  });

  // Formulaire de devis
  var form=document.getElementById('devis-form');
  if(!form) return;
  var t0=Date.now();
  var showMailto=function(body,service){
    var done=document.getElementById('devis-done');
    document.getElementById('devis-text').textContent=body;
    var mail=document.getElementById('devis-mailto');
    // Adresse lue dans le lien des pages services, absente de Contact et de ce script (robots à spam)
    if(mail) mail.href=mail.getAttribute('href').split('?')[0]+'?subject='+encodeURIComponent('Demande de devis — '+service)+'&body='+encodeURIComponent(body);
    form.hidden=true; done.hidden=false;
    try{(window.dataLayer=window.dataLayer||[]).push({event:'generate_lead',service:service,method:'mailto'});}catch(err){}
    done.scrollIntoView({behavior:'smooth',block:'start'});
  };
  // Un seul moyen de contact suffit ; sans e-mail, le téléphone doit être joignable (8 chiffres au moins)
  var tel=document.getElementById('f-tel'), mel=document.getElementById('f-email');
  var verifierContact=function(){
    var msg='';
    if(!mel.value.trim()){
      if(!tel.value.trim()) msg='Indiquez un téléphone ou un e-mail pour que nous puissions vous répondre.';
      else if(tel.value.replace(/\D/g,'').length<8) msg='Ce numéro de téléphone semble incomplet.';
    }
    tel.setCustomValidity(msg);
  };
  [tel,mel].forEach(function(c){ c.addEventListener('input',function(){ tel.setCustomValidity(''); }); });
  var sending=false;
  form.addEventListener('submit',function(e){
    e.preventDefault();
    if(sending) return;
    verifierContact();
    if(!form.reportValidity()) return;
    var v=function(id){var el=document.getElementById(id);return el?el.value.trim():'';};
    // Mission imposée par la page (champ caché) ou boutons cochés
    var service=Array.prototype.map.call(form.querySelectorAll('input[type=hidden][name="service"],input[name="service[]"]:checked'),function(el){return el.value;}).join(', ')||'Non précisé';
    var delai=form.querySelector('input[name="delai"]:checked');
    var body=[
      'Demande de devis — site gemetric.fr','',
      'Nom : '+v('f-nom'),
      'E-mail : '+(v('f-email')||'Non renseigné'),
      'Téléphone : '+(v('f-tel')||'Non renseigné'),
      'Besoin : '+service,
      'Adresse du bien : '+v('f-adresse'),
      'Échéance : '+(delai?delai.value:'Non précisée'),'',
      'Message :',v('f-message')
    ].join('\n');
    var t=document.getElementById('f-t'); if(t) t.value=String(Math.round((Date.now()-t0)/1000));
    var btn=form.querySelector('button[type=submit]'); sending=true; if(btn) btn.disabled=true;
    var finish=function(){ sending=false; if(btn) btn.disabled=false; };
    // Envoi direct par devis.php ; si le serveur ne répond pas (préversion sans PHP, panne), repli sur l'e-mail pré-rempli
    var fallback=function(){ finish(); showMailto(body,service); };
    if(!window.fetch || !window.FormData){ fallback(); return; }
    fetch(form.getAttribute('action')||'devis.php',{method:'POST',body:new FormData(form),headers:{'Accept':'application/json'}})
      .then(function(r){ return r.ok ? r.json() : null; })
      .then(function(j){
        if(!j || !j.ok){ fallback(); return; }
        finish(); form.hidden=true;
        var sent=document.getElementById('devis-sent'); sent.hidden=false;
        sent.scrollIntoView({behavior:'smooth',block:'start'});
        // Point d'accroche analytics : window.dataLayer (lead envoyé)
        try{(window.dataLayer=window.dataLayer||[]).push({event:'generate_lead',service:service,method:'form'});}catch(err){}
      })
      .catch(fallback);
  });
  var copy=document.getElementById('devis-copy');
  if(copy) copy.addEventListener('click',function(){
    var pre=document.getElementById('devis-text');
    var ok=function(){copy.textContent='Copié';setTimeout(function(){copy.textContent='Copier la demande';},2000);};
    var fallback=function(){var r=document.createRange();r.selectNodeContents(pre);var s=getSelection();s.removeAllRanges();s.addRange(r);copy.textContent='Texte sélectionné';};
    try{navigator.clipboard.writeText(pre.textContent).then(ok,fallback);}catch(err){fallback();}
  });
  var edit=document.getElementById('devis-edit');
  if(edit) edit.addEventListener('click',function(){form.hidden=false;document.getElementById('devis-done').hidden=true;});
})();

/* ===== Motion : révélations, en-tête ===== */
(function(){
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var root = document.documentElement;
  if (reduce) { document.querySelectorAll('svg').forEach(function(sv){ if (sv.pauseAnimations) { try { sv.setCurrentTime(8); sv.pauseAnimations(); } catch(e){} } }); }
  if (!('IntersectionObserver' in window) || reduce) return;
  root.classList.add('js');
  // Révélations : les éléments déjà visibles au chargement sont marqués tout de suite
  var targets = document.querySelectorAll('.rv, .rv-group, .photo, .hero-home, .hero-city, .carte-villes');
  var io = new IntersectionObserver(function(entries){
    entries.forEach(function(e){ if(e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target); } });
  }, {rootMargin:'0px 0px -8% 0px', threshold:0.08});
  targets.forEach(function(el){
    var r = el.getBoundingClientRect();
    if (r.top < innerHeight * 0.92) { requestAnimationFrame(function(){ el.classList.add('in'); }); }
    else io.observe(el);
  });

  // Nuage d'avis : chaque ligne est répétée jusqu'à couvrir l'écran, puis doublée pour boucler sans raccord visible
  var list = document.querySelector('.rev-list');
  if (list) {
    var fill = function(){
      list.querySelectorAll('.rev-track').forEach(function(track){
        var first = track.firstElementChild;
        while (track.children.length > 1) track.removeChild(track.lastElementChild);
        var half = Math.max(1, Math.ceil(track.parentNode.clientWidth / first.offsetWidth));
        for (var i = 1; i < half * 2; i++) { var c = first.cloneNode(true); c.setAttribute('aria-hidden','true'); track.appendChild(c); }
        track.style.animationDuration = Math.round(first.offsetWidth * half / 24) + 's'; // vitesse constante : 24 px/s
      });
    };
    fill();
    list.classList.add('rev-run');
    var lastW = innerWidth, timer;
    addEventListener('resize', function(){ if (innerWidth === lastW) return; lastW = innerWidth; clearTimeout(timer); timer = setTimeout(fill, 200); });
    var pause = document.querySelector('.rev-pause');
    if (pause) {
      pause.hidden = false;
      pause.addEventListener('click', function(){
        var off = list.classList.toggle('rev-paused');
        pause.classList.toggle('is-paused', off);
        pause.setAttribute('aria-label', off ? 'Relancer le défilement des avis' : 'Mettre en pause le défilement des avis');
      });
    }
  }

  // Animations en boucle suspendues hors de l'écran (laser du hero, avis, halo du bandeau)
  var loops = new IntersectionObserver(function(entries){
    entries.forEach(function(e){
      e.target.classList.toggle('is-off', !e.isIntersecting);
      var sv = e.target.querySelector('.hl-svg');
      if (sv && sv.pauseAnimations) { if (e.isIntersecting) sv.unpauseAnimations(); else sv.pauseAnimations(); }
    });
  });
  document.querySelectorAll('.hl-card, .rev-list, .band').forEach(function(el){ loops.observe(el); });

  // Parallax sans animation-timeline (Firefox, anciens Safari) : progression 0 → 1 de chaque scène dans --p
  var scenes = [];
  if (!(window.CSS && CSS.supports && CSS.supports('animation-timeline: view()'))) scenes = Array.prototype.slice.call(document.querySelectorAll('.px-scene'));
  function parallax(){
    var h = innerHeight;
    scenes.map(function(el){ return el.getBoundingClientRect(); }).forEach(function(r, i){
      if (r.bottom < -100 || r.top > h + 100) return;
      var p = scenes[i].classList.contains('px-exit') ? -r.top / r.height : (h - r.top) / (h + r.height);
      scenes[i].style.setProperty('--p', Math.min(1, Math.max(0, p)).toFixed(4));
    });
  }

  // En-tête compact au scroll
  var ticking = false;
  function onScroll(){ root.classList.toggle('is-scrolled', scrollY > 30); if (scenes.length) parallax(); ticking = false; }
  addEventListener('scroll', function(){ if(!ticking){ ticking = true; requestAnimationFrame(onScroll); } }, {passive:true});
  onScroll();
})();
