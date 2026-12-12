(function(){
  const P=window.MEDIA_PREFIX||"../media/imagens/";
  const C="/catalogo/";
  const ALL=[
    {slug:"walis-tingting", pais:"Filipinas", clue:"Feixe de nervuras duras da folha de coqueiro, típico de quintal."},
    {slug:"edo-hoki", pais:"Japão", clue:"Cabeça achatada de sorgo, costurada em fileiras, cabo de bambu, feita para tatame."},
    {slug:"igbale", pais:"Nigéria", clue:"Feixe curto de nervuras de palmeira, usado na mão, sem cabo longo."},
    {slug:"phool-jhaadu", pais:"Índia", clue:"Vassoura macia e curta de capim; em muitas casas, uma nova se compra no Dhanteras."},
    {slug:"besom", pais:"Reino Unido", clue:"Feixe redondo de urze ou bétula, a vassoura de jardim que o folclore associou às bruxas."},
    {slug:"take-boki", pais:"Japão", clue:"Leque de galhos de bambu dos jardins e templos, para cascalho e folhas."},
    {slug:"vassoura-de-piacava", pais:"Brasil", clue:"Fibra escura de palmeira, a clássica de área externa brasileira."},
    {slug:"vassoura-de-palha", pais:"Brasil", clue:"Fibra amarela de sorgo-vassoura, achatada e costurada, tradicional de casa."},
    {slug:"scopa-di-saggina", pais:"Itália", clue:"Prima italiana da palha: sorgo achatado, chamado saggina."},
    {slug:"escoba-de-raiz", pais:"México", clue:"Feita da raiz dura de um capim (zacatón), para esfregar pátio rústico."},
    {slug:"vassoura-de-palma", pais:"Marrocos", clue:"Vassoura de mão de folha de palmeira, com cabo trançado."},
    {slug:"venik", pais:"Rússia", clue:"A curta da casa; a de cabo longo, da rua, tem outro nome: metlá."}
  ];
  const paises=[...new Set(ALL.map(x=>x.pais))];
  function shuffle(a){ const b=a.slice(); for(let i=b.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1)); [b[i],b[j]]=[b[j],b[i]];} return b; }
  const round=shuffle(ALL).slice(0,8);
  const root=document.getElementById("game");
  let i=0, score=0, log=[];
  function opts(correct){
    const pool=paises.filter(p=>p!==correct);
    return shuffle([correct, ...shuffle(pool).slice(0,3)]);
  }
  function render(){
    if(i>=round.length) return end();
    const it=round[i];
    const t=VAS.tipos[it.slug];
    const img=VAS.fotos[it.slug] ? `<img src="${P+VAS.fotos[it.slug]}" alt="${t.nome}." width="600" height="600" decoding="async">` : "";
    const choices=opts(it.pais);
    root.innerHTML=`
      <p class="quiz__step">Vassoura ${i+1} de ${round.length} · acertos: ${score}</p>
      <div class="guess">
        <figure class="guess__art">${img}<figcaption class="guess__clue">${it.clue}</figcaption></figure>
        <div>
          <h2 style="font-family:var(--display);letter-spacing:-.03em;margin:0 0 12px;font-size:1.5rem">De que país é esta vassoura?</h2>
          <ul class="opts">${choices.map(p=>`<li><button type="button" data-p="${p}">${p}</button></li>`).join("")}</ul>
        </div>
      </div>`;
    root.querySelectorAll(".opts button").forEach(b=>b.addEventListener("click", ev=>{
      root.querySelectorAll(".opts button").forEach(x=>x.disabled=true);
      const p=ev.currentTarget.dataset.p;
      const ok=p===it.pais;
      if(ok) score++;
      log.push({it, p, ok});
      ev.currentTarget.style.background = ok ? "#cfe9d4" : "#f4c7c7";
      ev.currentTarget.textContent += ok ? " ✓ certo" : " ✗";
      if(!ok) root.querySelectorAll(".opts button").forEach(x=>{ if(x.dataset.p===it.pais){ x.style.background="#cfe9d4"; x.textContent+=" ✓ era este"; } });
      const nx=document.createElement("p"); nx.className="guess-next";
      nx.innerHTML=`<button type="button" class="btn">${i+1<round.length?"Próxima vassoura":"Ver o resultado"}</button>`;
      root.querySelector(".opts").after(nx);
      const nb=nx.querySelector("button"); nb.onclick=()=>{ i++; render(); if(root.getBoundingClientRect().top<0) root.scrollIntoView({block:"start",behavior:"smooth"}); }; nb.focus({preventScroll:true});
    }));
  }
  function end(){
    root.innerHTML=`
      <p class="quiz__step">Fim de jogo</p>
      <h2 class="h2" style="font-size:2rem">Você acertou ${score} de ${round.length}</h2>
      <p>${score===8?"Varreu o mapa inteiro.":score>=5?"Bom olho. O catálogo tem as fichas para cravar o resto.":"O mundo da vassoura é maior do que parece — e cada tipo destes tem página no site."}</p>
      <ul>${log.map(l=>`<li>${l.ok?"Certo":("Era "+l.it.pais+": você disse "+l.p)} — <a href="${C}${l.it.slug}">${VAS.tipos[l.it.slug].nome}</a></li>`).join("")}</ul>
      <p><button class="btn" id="again">Jogar de novo</button>
         <a class="btn btn--ghost" href="/vassouras-do-mundo">Vassouras pelo mundo</a></p>`;
    document.getElementById("again").onclick=()=>{ i=0; score=0; log=[]; round.splice(0,round.length,...shuffle(ALL).slice(0,8)); render(); };
  }
  render();
})();
