(() => {
  const board = document.querySelector('.gr-board');
  const cards = [...board.querySelectorAll('.gr-card')];
  const nav = [...board.querySelectorAll('.gr-nav a')];
  const back = board.querySelector('#gr-back');
  let current = '', trail = [];
  const fromURL = () => cards.find(c => '#'+c.id === location.hash)?.id || 'video';
  function show(id, focus, track) {
    if (track && current && current !== id) trail.push(current);
    current = id;
    cards.forEach(c => { c.hidden = c.id !== id });
    nav.forEach(a => { if (a.dataset.route === id) a.setAttribute('aria-current','step'); else a.removeAttribute('aria-current') });
    back.hidden = !trail.length;
    if (focus) { const title = document.getElementById(id+'-title'); title.focus({preventScroll:true}); board.scrollIntoView({block:'start',behavior:'instant'}) }
  }
  function go(id, track=true) { if (id!==current) history.pushState(null,'','#'+id); show(id,true,track) }
  board.addEventListener('click', e => {
    const a = e.target.closest('a[data-route]'); if (!a || e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return;
    e.preventDefault(); go(a.dataset.route);
  });
  back.addEventListener('click', () => { if(trail.length) go(trail.pop(),false) });
  board.querySelector('nav').addEventListener('keydown', e => {
    const i = nav.indexOf(e.target); if(i < 0) return;
    const j = {ArrowRight:(i+1)%5,ArrowLeft:(i+4)%5,Home:0,End:4}[e.key];
    if(j === undefined) return; e.preventDefault(); nav[j].focus(); 
  });
  window.addEventListener('popstate',()=>{ trail=[]; show(fromURL(),false,false) });
  show(fromURL(),false,false);
})();
