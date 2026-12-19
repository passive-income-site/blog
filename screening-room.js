document.querySelectorAll('[data-screening]').forEach(section => {
  const media = section.querySelector('[data-screening-media]');
  const id = section.dataset.screening;
  if (!media || !/^[\w-]{11}$/.test(id)) return;
  const chapterLinks = [...section.querySelectorAll('[data-screening-start]')];
  section.addEventListener('click', e => {
    const link = e.target.closest('[data-screening-start]');
    if (!link || e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    const start = Number(link.dataset.screeningStart);
    if (!Number.isInteger(start) || start < 0) return;
    e.preventDefault();
    let iframe = media.querySelector('iframe');
    if (!iframe) {
      iframe = document.createElement('iframe');
      iframe.title = section.dataset.screeningTitle || 'One Game, Two Loops: AllPassive walkthrough';
      iframe.referrerPolicy = 'strict-origin-when-cross-origin';
      iframe.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
      iframe.allowFullscreen = true;
      media.replaceChildren(iframe);
    }
    iframe.src = 'https://www.youtube-nocookie.com/embed/' + id + '?autoplay=1&playsinline=1&start=' + start;
    chapterLinks.forEach(a => {
      if (a === link && link.closest('.ap-screening-chapters')) a.setAttribute('aria-current','true');
      else a.removeAttribute('aria-current');
    });
    iframe.focus({preventScroll:true});
  });
});
