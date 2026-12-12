(function(){
  const P=window.MEDIA_PREFIX||"../media/imagens/";
  const C="/catalogo/";
  const pairs=["vassoura-de-piacava","edo-hoki","walis-tingting","igbale","phool-jhaadu","besom","take-boki","vassoura-de-palha"];
  const grid=document.getElementById("grid");
  const hud=document.getElementById("hud");
  let closer=0, deck=[], open=[], lock=false, moves=0, found=0, t0=0, timer;
  function shuffle(a){ for(let i=a.length-1;i>0;i--){ const j=Math.floor(Math.random()*(i+1)); [a[i],a[j]]=[a[j],a[i]]; } return a; }
  function setHud(){
    const s=t0?Math.floor((Date.now()-t0)/1000):0;
    hud.innerHTML=`<span>Movimentos: <b>${moves}</b></span> <span>Pares: <b>${found}/8</b></span> <span>Tempo: <b>${s}s</b></span>`;
  }
  function build(){
    clearTimeout(closer); found=0; moves=0; open=[]; lock=false; t0=Date.now();
    deck=shuffle(pairs.concat(pairs).map((slug,i)=>({slug, id:i+"-"+Math.random()})));
    grid.innerHTML=deck.map((c,idx)=>{
      const t=VAS.tipos[c.slug];
      const img=VAS.fotos[c.slug] ? `<img src="${P+VAS.fotos[c.slug]}" alt="" width="320" height="224" decoding="async">` : "";
      return `<button type="button" class="mcard" data-i="${idx}" aria-label="Carta virada">
        <span class="mcard__face mcard__back">vassoura</span>
        <span class="mcard__face mcard__front">${img}<span class="mcard__name">${t.nome}</span></span>
      </button>`;
    }).join("");
    grid.querySelectorAll(".mcard").forEach(b=>b.addEventListener("click", onFlip));
    clearInterval(timer); timer=setInterval(setHud, 250); setHud();
  }
  function closePair(){
    clearTimeout(closer);
    open.forEach(k=>{ grid.children[k].classList.remove("is-flip"); grid.children[k].setAttribute("aria-label","Carta virada"); });
    open=[]; lock=false;
  }
  function onFlip(ev){
    const b=ev.currentTarget; const i=+b.dataset.i;
    if(b.classList.contains("is-flip") || b.classList.contains("is-match")) return;
    if(lock) closePair();   // a tap while a wrong pair is showing closes it at once and opens the new card
    b.classList.add("is-flip"); b.setAttribute("aria-label", VAS.tipos[deck[i].slug].nome);
    open.push(i);
    if(open.length===2){
      moves++; setHud();
      const [a,c]=open; const A=deck[a].slug, B=deck[c].slug;
      if(A===B){
        grid.children[a].classList.add("is-match");
        grid.children[c].classList.add("is-match");
        found++; open=[]; if(found===8) win();
      } else {
        lock=true;
        closer=setTimeout(closePair, 1200);   // time to look at both cards
      }
    }
  }
  function win(){
    clearInterval(timer); setHud();
    const s=Math.floor((Date.now()-t0)/1000);
    document.getElementById("end").hidden=false;
    document.getElementById("end").innerHTML=`<p class="h2" style="font-size:1.4rem">Memória varrida.</p>
      <p>Oito pares em <b>${moves}</b> movimentos e <b>${s}s</b>. Cada tipo tem ficha no <a href="/catalogo">catálogo</a>.</p>
      <p><button class="btn" id="again">Jogar de novo</button></p>`;
    document.getElementById("again").onclick=()=>{document.getElementById("end").hidden=true; build(); grid.scrollIntoView({block:"start",behavior:"smooth"});};
    document.getElementById("end").scrollIntoView({block:"center",behavior:"smooth"});
  }
  document.getElementById("restart").onclick=()=>{document.getElementById("end").hidden=true; build();};
  build();
})();
