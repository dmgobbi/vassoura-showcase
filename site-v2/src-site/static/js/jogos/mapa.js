(function(){
  const pins=[
    {id:"br", nome:"Brasil", x:302, y:268, tipos:[
      {slug:"vassoura-de-piacava", nome:"Vassoura de piaçava"},
      {slug:"vassoura-de-palha", nome:"Vassoura de palha"}]},
    {id:"us", nome:"Estados Unidos", x:168, y:148, tipos:[{slug:"vassoura-shaker", nome:"Vassoura achatada de sorgo (Shaker)"}]},
    {id:"mx", nome:"México", x:150, y:190, tipos:[{slug:"escoba-de-raiz", nome:"Escoba de raíz"}]},
    {id:"gb", nome:"Reino Unido", x:388, y:118, tipos:[{slug:"besom", nome:"Besom de urze"}]},
    {id:"it", nome:"Itália", x:428, y:148, tipos:[{slug:"scopa-di-saggina", nome:"Scopa di saggina"}]},
    {id:"ma", nome:"Marrocos", x:378, y:178, tipos:[{slug:"vassoura-de-palma", nome:"Vassoura de palma marroquina"}]},
    {id:"ng", nome:"Nigéria", x:428, y:220, tipos:[{slug:"igbale", nome:"Igbale"}]},
    {id:"ru", nome:"Rússia", x:520, y:110, tipos:[{slug:"venik", nome:"Vénik"}]},
    {id:"in", nome:"Índia", x:560, y:190, tipos:[{slug:"phool-jhaadu", nome:"Phool jhaadu"}]},
    {id:"cn", nome:"China", x:630, y:160, tipos:[
      {slug:"vassoura-das-pradarias", nome:"Vassoura das pradarias"},
      {slug:"vassoura-de-bambu", nome:"Vassoura de bambu chinesa"}]},
    {id:"vn", nome:"Vietnã", x:650, y:200, tipos:[{slug:"choi-dot", nome:"Chổi đót"}]},
    {id:"ph", nome:"Filipinas", x:690, y:210, tipos:[
      {slug:"walis-tingting", nome:"Walis tingting"},
      {slug:"walis-tambo", nome:"Walis tambo"}]},
    {id:"kr", nome:"Coreia", x:700, y:150, tipos:[{slug:"bitjaru", nome:"Bitjaru"}]},
    {id:"jp", nome:"Japão", x:730, y:155, tipos:[
      {slug:"edo-hoki", nome:"Edo hōki"},
      {slug:"shuro-hoki", nome:"Shuro-bōki"},
      {slug:"take-boki", nome:"Take-bōki"}]}
  ];
  const C="/catalogo/";
  const g=document.getElementById("pins");
  const card=document.getElementById("mapa-card");
  pins.forEach(p=>{
    const a=document.createElementNS("http://www.w3.org/2000/svg","g");
    a.setAttribute("class","pin"); a.setAttribute("tabindex","0"); a.setAttribute("role","button");
    a.setAttribute("aria-label", p.nome); a.dataset.id=p.id;
    a.innerHTML=`<circle class="pin__hit" cx="${p.x}" cy="${p.y}" r="16"/><circle cx="${p.x}" cy="${p.y}" r="6"/>`;
    const go=()=>show(p);
    a.addEventListener("click", go);
    a.addEventListener("keydown", ev=>{ if(ev.key==="Enter"||ev.key===" "){ ev.preventDefault(); go(); }});
    g.appendChild(a);
  });
  function chipsOn(p){ document.querySelectorAll(".mapa__chips .chipbtn").forEach(b=>{ const on=b.dataset.id===p.id; b.classList.toggle("is-on",on); b.setAttribute("aria-pressed",on?"true":"false"); }); }
  function show(p){
    document.querySelectorAll(".mapa .pin").forEach(el=>el.setAttribute("aria-current", el.dataset.id===p.id?"true":"false"));
    chipsOn(p);
    card.innerHTML=`<p><strong>${p.nome}</strong></p><p>${p.tipos.map(t=>`<a href="${C}${t.slug}">${t.nome}</a>`).join(" · ")}</p>
      <p style="color:var(--ink-2);font-size:.9rem;margin:.4em 0 0">Pinos só com ficha no catálogo de vassoura.com.br. Não há ponto inventado.</p>`;
  }
  // the same choice as buttons big enough for a finger (the dots are small on a phone)
  const chips=document.createElement("div"); chips.className="mapa__chips"; chips.setAttribute("role","group"); chips.setAttribute("aria-label","Escolha um país");
  pins.forEach(p=>{ const b=document.createElement("button"); b.type="button"; b.className="chipbtn"; b.textContent=p.nome; b.dataset.id=p.id; b.addEventListener("click",()=>show(p)); chips.appendChild(b); });
  card.parentNode.insertBefore(chips, card);
  show(pins[0]);
})();
