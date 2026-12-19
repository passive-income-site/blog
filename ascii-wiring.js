(() => {
  for (const board of document.querySelectorAll('[data-patch-board]')) {
    const tabs = [...board.querySelectorAll('[data-patch-select]')];
    const panels = [...board.querySelectorAll('[data-patch-route]')];
    const activate = (choice, all) => all.forEach(a => a === choice ? a.setAttribute('aria-current','true') : a.removeAttribute('aria-current'));
    const showPanel = panel => {
      panels.forEach(p => p.hidden = p !== panel);
      activate(tabs[panels.indexOf(panel)], tabs);
    };
    function group(links, callback) {
      links.forEach((link,i) => {
        link.setAttribute('aria-controls', link.hash.slice(1));
        link.addEventListener('click', e => {
          if (e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
          e.preventDefault(); callback(i);
        });
        link.addEventListener('keydown', e => {
          const next = {ArrowRight:(i+1)%links.length,ArrowLeft:(i+links.length-1)%links.length,Home:0,End:links.length-1}[e.key];
          if (next === undefined) return;
          e.preventDefault(); links[next].focus(); callback(next);
        });
      });
    }
    const activeSteps = [];
    panels.forEach((panel,pi) => {
      const steps = [...panel.querySelectorAll('[data-stop]')], details = [...panel.querySelectorAll('[data-stop-detail]')];
      activeSteps[pi] = i => { activate(steps[i], steps); details.forEach((d,j) => d.hidden = j !== i); };
      group(steps, activeSteps[pi]); activeSteps[pi](0);
    });
    group(tabs, i => showPanel(panels[i]));
    showPanel(panels[0]);
    function openFragment() {
      const el = document.getElementById(location.hash.slice(1));
      const panel = el && el.closest('[data-patch-route]');
      if (!panels.includes(panel)) return;
      showPanel(panel);
      const i = [...panel.querySelectorAll('[data-stop-detail]')].indexOf(el);
      if (i !== -1) activeSteps[panels.indexOf(panel)](i);
    }
    openFragment(); window.addEventListener('hashchange', openFragment);
  }
})();
