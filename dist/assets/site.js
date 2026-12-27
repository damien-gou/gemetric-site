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
  // Menu mobile : fige la page pendant l'ouverture
  var mb=document.querySelector('details.menu-btn');
  if(mb) mb.addEventListener('toggle',function(){ document.documentElement.classList.toggle('menu-open', mb.open); });
  document.querySelectorAll('details.dd,details.menu-btn').forEach(function(d){
    d.addEventListener('focusout',function(e){ if(d.open && e.relatedTarget && !d.contains(e.relatedTarget)) d.removeAttribute('open'); });
  });

  // Pré-sélection du service depuis l'ancre (contact.html#bornage)
  var sel=document.getElementById('f-service');
  if(sel && sel.options && location.hash){
    var h=location.hash.slice(1);
    Array.prototype.forEach.call(sel.options,function(o){ if(o.dataset.key===h) sel.value=o.value; });
  }

  // Formulaire de devis
  var form=document.getElementById('devis-form');
  if(!form) return;
  var t0=Date.now();
  var showMailto=function(body,service){
    var done=document.getElementById('devis-done');
    document.getElementById('devis-text').textContent=body;
    var mail=document.getElementById('devis-mailto');
    mail.href='mailto:contact@gemetric.fr?subject='+encodeURIComponent('Demande de devis — '+service)+'&body='+encodeURIComponent(body);
    form.hidden=true; done.hidden=false;
    try{(window.dataLayer=window.dataLayer||[]).push({event:'generate_lead',service:service,method:'mailto'});}catch(err){}
    done.scrollIntoView({behavior:'smooth',block:'start'});
  };
  var sending=false;
  form.addEventListener('submit',function(e){
    e.preventDefault();
    if(sending || !form.reportValidity()) return;
    var v=function(id){var el=document.getElementById(id);return el?el.value.trim():'';};
    var body=[
      'Demande de devis — site gemetric.fr','',
      'Nom : '+v('f-nom'),
      'E-mail : '+v('f-email'),
      'Téléphone : '+v('f-tel'),
      'Type de mission : '+v('f-service'),
      'Adresse du bien : '+v('f-adresse'),
      'Échéance : '+v('f-delai'),'',
      'Message :',v('f-message')
    ].join('\n');
    var service=v('f-service');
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
  var targets = document.querySelectorAll('.rv, .rv-group, .photo, .hero-home, .hero-city');
  var io = new IntersectionObserver(function(entries){
    entries.forEach(function(e){ if(e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target); } });
  }, {rootMargin:'0px 0px -8% 0px', threshold:0.08});
  targets.forEach(function(el){
    var r = el.getBoundingClientRect();
    if (r.top < innerHeight * 0.92) { requestAnimationFrame(function(){ el.classList.add('in'); }); }
    else io.observe(el);
  });
  // Filet de sécurité : tout est révélé au bout de 4 s quoi qu'il arrive
  setTimeout(function(){ targets.forEach(function(el){ el.classList.add('in'); }); }, 4000);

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

  // En-tête compact au scroll
  var ticking = false;
  function onScroll(){ root.classList.toggle('is-scrolled', scrollY > 30); ticking = false; }
  addEventListener('scroll', function(){ if(!ticking){ ticking = true; requestAnimationFrame(onScroll); } }, {passive:true});
  onScroll();
})();
