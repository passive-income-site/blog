/* Native details remain operable without JavaScript. Deep links open their panel. */
(() => {
  const panels = [...document.querySelectorAll('.sf-menu details')];
  function reveal() {
    const id = location.hash.slice(1);
    const panel = panels.find(p => p.id === id);
    if (panel) { panel.open = true; panel.scrollIntoView({block:'start'}); }
  }
  panels.forEach(p => p.addEventListener('toggle', () => {
    if (p.open) panels.forEach(other => { if (other !== p) other.open = false; });
  }));
  reveal(); window.addEventListener('hashchange', reveal);
})();
