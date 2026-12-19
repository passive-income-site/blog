(() => {
  for (const board of document.querySelectorAll('[data-patch-board]')) {
    const group = board.querySelector('.patch-board__controls');
    const status = board.querySelector('[data-patch-status]');
    const controls = [...group.querySelectorAll('[data-patch-select]')];
    for (const button of controls) {
      button.addEventListener('click', () => {
        const route = button.dataset.patchSelect;
        board.dataset.patchActive = route;
        for (const control of controls) {
          control.setAttribute('aria-pressed', String(control === button));
        }
        for (const row of board.querySelectorAll('[data-patch-route]')) {
          row.classList.toggle('patch-route--active', row.dataset.patchRoute === route);
        }
        status.textContent = route === 'all'
          ? 'Showing all routes.'
          : 'Highlighted: ' + button.textContent.trim() + '.';
      });
    }
    group.hidden = false;
  }
})();
