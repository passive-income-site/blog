/* Native links remain useful if scripts are off. On supported browsers, inspect a frame without leaving the story. */
(() => {
  const story = document.querySelector('.ev-story');
  if (!story) return;
  const openFragment = () => {
    if (!location.hash) return;
    let id; try {id = decodeURIComponent(location.hash.slice(1));} catch (_) {return;}
    const target = document.getElementById(id);
    const notes = target && (target.closest('details.ev-notes') || (target.matches('.ev-notes') ? target : null));
    if (notes && !notes.open) { notes.open = true; requestAnimationFrame(() => target.scrollIntoView()); }
  };
  openFragment(); addEventListener('hashchange', openFragment);
  if (!window.HTMLDialogElement || typeof HTMLDialogElement.prototype.showModal !== 'function') return;
  const dialog = document.createElement('dialog'); dialog.className = 'ev-note-dialog'; dialog.setAttribute('aria-label','Enlarged source image');
  const close = document.createElement('button'); close.type = 'button'; close.textContent='Close image ×';
  const image = new Image(), caption=document.createElement('p'); dialog.append(close,image,caption); document.body.append(dialog);
  let opener;
  close.addEventListener('click',()=>dialog.close());
  dialog.addEventListener('click',e=>{if(e.target===dialog)dialog.close();});
  dialog.addEventListener('close',()=>{image.removeAttribute('src');if(opener)opener.focus({preventScroll:true});});
  story.addEventListener('click',e=>{
    const link=e.target.closest('a.ev-enlarge'); if(!link || e.button!==0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    const thumb=link.querySelector('img'); if(!thumb)return;
    e.preventDefault(); opener=link; image.src=link.href; image.alt=thumb.alt; caption.textContent=link.closest('figure')?.querySelector('figcaption')?.innerText || thumb.alt; dialog.showModal(); close.focus();
  });
})();
