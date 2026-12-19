/* Progressive layout: Markdown and its heading anchors still work with no JS. */
(() => {
  const body = document.querySelector('.legacy-body');
  if (!body) return;
  const front = document.querySelector('.edition-cover');
  const main = body.querySelector('[itemprop=articleBody]') || body;
  const mediaOnly = el => !!el && (el.tagName === 'FIGURE' || (el.tagName === 'P' && el.children.length === 1 && el.firstElementChild.tagName === 'IMG' && !el.textContent.trim()));
  if (front) {
    for (const el of Array.from(main.children)) {
      if (el.matches('h2')) break;
      if (mediaOnly(el) && el.tagName === 'P') {
        const src = el.querySelector('img')?.getAttribute('src') || '';
        if (/(?:miningblocks|leadsleap|faucetpay-dutchycorp|rollercoin-event)-cover\.webp$/i.test(src)) el.remove();
      }
      if (el.querySelector('strong')?.textContent === 'Jump to:' && document.querySelector('.ascii-section-nav')) el.remove();
    }
  }
  // Build a spread from one real illustration and its existing surrounding copy.
  const headings = Array.from(main.children).filter(el=>el.tagName === 'H2');
  for (const h of headings) {
    const section = document.createElement('section'); section.className='edition-sheet';
    const run=[]; let sibling=h.nextElementSibling;
    while(sibling && sibling.tagName!=='H2' && !sibling.matches('aside,footer,.article-referrals,.post-footer')) {
      run.push(sibling); sibling=sibling.nextElementSibling;
    }
    const art=run.find(el=>mediaOnly(el) && !!el.querySelector('img') && !el.querySelector('iframe,video'));
    const story=document.createElement('div'); story.className='edition-story';
    h.before(section); section.append(h,story);
    const caption = art?.nextElementSibling;
    const isCaption = caption?.matches('p') && caption.children.length===1 && caption.firstElementChild.tagName==='EM';
    for (const part of run) if (part!==art && !(isCaption && part===caption)) story.append(part);
    if(art){
      section.classList.add('edition-illustrated');
      const margin=document.createElement('div');margin.className='edition-margin';section.append(margin);margin.append(art);
      if (isCaption) margin.append(caption);
    }
  }
  if(!window.HTMLDialogElement) return;
  const dlg=document.createElement('dialog');dlg.className='edition-lightbox';dlg.setAttribute('aria-label','Full size article image');
  const close=document.createElement('button');close.type='button';close.textContent='Close ×';
  const image=new Image(); dlg.append(close,image);document.body.append(dlg);
  close.addEventListener('click',()=>dlg.close());
  dlg.addEventListener('click',ev=>{if(ev.target===dlg)dlg.close()});
  for(const img of main.querySelectorAll('figure img, p > img')) {
    if(img.closest('a,button') || img.classList.contains('emoji')) continue;
    const open=document.createElement('button');open.className='edition-expand';open.type='button';
    open.setAttribute('aria-label','Enlarge: '+(img.alt || 'article image'));
    img.before(open);open.append(img);
    open.addEventListener('click',()=>{image.src=img.currentSrc||img.src;image.alt=img.alt;dlg.showModal();close.focus();});
  }
})();
