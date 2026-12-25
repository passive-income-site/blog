(()=>{
 const links=[...document.querySelectorAll('[data-mode]')],panels=[...document.querySelectorAll('[data-panel]')];
 function activate(mode){
   links.forEach(a=>a.setAttribute('aria-current',String(a.dataset.mode===mode)));
   panels.forEach(p=>p.hidden=p.dataset.panel!==mode);
 }
 const advanced=new Set(['#systems','#advanced-panel','#case-ads','#case-wallet','#case-publishing','#traffic-route','#pool-route','#destination-route']);
 const beginner=new Set(['#map','#beginner-panel','#guides']);
 function fromHash(){if(advanced.has(location.hash))activate('advanced');else if(beginner.has(location.hash)||!location.hash)activate('beginner')}
 fromHash();addEventListener('hashchange',fromHash);
 links.forEach(a=>a.addEventListener('click',()=>activate(a.dataset.mode)));
 const cards=[...document.querySelectorAll('[data-card]')],buttons=[...document.querySelectorAll('[data-filter]')],input=document.getElementById('platform-search'),status=document.getElementById('filter-status');
 if(input&&status){let filter='all';function update(){
   const q=input.value.toLowerCase().trim();let found=0;
   cards.forEach(c=>{const visible=(filter==='all'||filter===c.dataset.group)&&c.dataset.search.toLowerCase().includes(q);c.hidden=!visible;if(visible)found++});
   status.textContent=found+' '+(found===1?'guide':'guides')+(found===0?' – try a different search.':'');
 }
 buttons.forEach(b=>b.addEventListener('click',()=>{filter=b.dataset.filter;buttons.forEach(x=>x.setAttribute('aria-pressed',String(x===b)));update()}));input.addEventListener('input',update);update()}
})();
