(() => {
  const root = document.querySelector('[data-walkmap]');
  if (!root) return;
  const routes = [...root.querySelectorAll('[data-route]')];
  const choices = [...root.querySelectorAll('[data-choice]')];
  if (!routes.length) return;
  function show(hash, interactive=false) {
    let target = document.getElementById(hash.slice(1));
    const route = target?.closest('[data-route]');
    if (!route && hash && hash !== '#loop-map') return false;
    const selected = route || routes[0];
    const active = target?.matches('[data-step]') ? target : selected.querySelector('[data-step]');
    routes.forEach(r => { r.hidden = r !== selected; });
    choices.forEach(a => { if(a.dataset.choice === selected.dataset.route) a.setAttribute('aria-current','true'); else a.removeAttribute('aria-current'); });
    root.querySelectorAll('[data-step]').forEach(s => { s.hidden = s !== active; });
    root.querySelectorAll('.walkstrip a').forEach(a => { if(a.hash === '#'+active.id) a.setAttribute('aria-current','step'); else a.removeAttribute('aria-current'); });
    if (interactive) {
      const focus = hash === '#loop-map' ? choices[0] : active.querySelector('h4');
      focus.focus({preventScroll:true});
      const el = hash === '#loop-map' ? root : selected;
      const top = el.getBoundingClientRect().top;
      if(top < 0 || top > innerHeight*.44) el.scrollIntoView({block:'start'});
    }
    return true;
  }
  show(''); show(location.hash);
  root.addEventListener('click', e => {
    const link = e.target.closest('a[href^="#"]');
    if (!link || e.metaKey || e.ctrlKey || e.altKey || e.shiftKey || e.button !== 0 || !show(link.hash,true)) return;
    e.preventDefault();
    if(location.hash !== link.hash) history.pushState(null,'',link.hash);
  });
  addEventListener('hashchange', () => { show(location.hash); });
  addEventListener('popstate', () => { show(location.hash); });
})();
