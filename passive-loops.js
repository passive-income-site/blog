(() => {
  'use strict';
  for (const card of document.querySelectorAll('details[data-loop-key]')) {
    const store = 'allpassive:loop:v1:' + card.dataset.loopKey;
    const boxes = Array.from(card.querySelectorAll('input[data-step]'));
    const status = card.querySelector('[data-loop-status]');
    const reset = card.querySelector('[data-loop-reset]');
    if (!boxes.length || !status || !reset) continue;
    const read = () => { try { const v = JSON.parse(localStorage.getItem(store)); return Array.isArray(v) ? v : []; } catch { return []; } };
    for (const box of boxes) box.checked = read().includes(box.dataset.step);
    const paint = () => {
      const values = boxes.filter(b => b.checked).map(b => b.dataset.step);
      status.textContent = values.length + ' of ' + boxes.length + ' steps checked';
      reset.disabled = values.length === 0;
      return values;
    };
    const save = () => { try { localStorage.setItem(store, JSON.stringify(paint())); } catch { paint(); } };
    paint();
    card.addEventListener('change', event => {
      if (boxes.includes(event.target)) save();
    });
    reset.addEventListener('click', () => { for (const box of boxes) box.checked = false; save(); boxes[0].focus(); });
  }
  function openLinkedLoop() {
    const id = location.hash.slice(1);
    if (!id) return;
    const item = document.getElementById(id);
    if (item?.matches('details[data-loop-key]')) item.open = true;
    if (item?.closest('details[data-loop-key]')) item.closest('details[data-loop-key]').open = true;
  }
  document.addEventListener('click', event => {
    const link = event.target.closest('[data-atlas-step]');
    if (!link || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    const step = document.getElementById(link.hash.slice(1));
    const detail = step?.closest('details[data-loop-key]');
    if (!detail) return;
    detail.open = true;
    step.querySelector('input')?.focus({preventScroll: true});
  });
  openLinkedLoop();
  window.addEventListener('hashchange', openLinkedLoop);
})();
