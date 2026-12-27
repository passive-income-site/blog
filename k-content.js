(()=>{const e=document.getElementById("k-saved-count");if(!e)return;try{e.textContent=JSON.parse(localStorage.getItem("allpassive-navigator-paths-v1")||"[]").length}catch{}})();
