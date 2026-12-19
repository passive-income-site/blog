(() => {
 for (const deck of document.querySelectorAll('.ap-deck')) {
  const slides = [...deck.querySelectorAll('details')];
  const picker = document.createElement('div');
  picker.className = 'ap-picker'; picker.setAttribute('role','group');
  picker.setAttribute('aria-label',deck.getAttribute('aria-label'));
  const controls = slides.map((s,i) => {
   const b = document.createElement('button'); b.type='button';
   s.id=s.id||deck.id+'-choice-'+(i+1); b.setAttribute('aria-controls',s.id);
   b.textContent=s.querySelector('summary').textContent.trim();
   b.addEventListener('click',()=>select(i)); picker.append(b); return b;
  });
  function select(n) {slides.forEach((s,i)=>{s.hidden=i!==n;s.open=i===n;controls[i].setAttribute('aria-pressed',String(i===n));});}
  deck.prepend(picker); deck.classList.add('ap-ready'); select(Math.max(0,slides.findIndex(s=>'#'+s.id===location.hash)));window.addEventListener('hashchange',()=>{const found=slides.findIndex(s=>'#'+s.id===location.hash);if(found>=0){select(found);deck.scrollIntoView();}});
 }
})();
