(function(){
  const P=window.MEDIA_PREFIX||"../media/videos/";
  const clips=[
    {id:"passadas", g:"tecnica", label:"Passadas curtas", src:"tut-passadas-curtas.mp4",
      cap:"Close da vassoura juntando poeira e fios no piso liso."},
    {id:"pa", g:"tecnica", label:"A pá", src:"tut-pa.mp4",
      cap:"A borda da pá encostada no piso, o monte entrando com passadas curtas. A linha que sobra sai melhor se a pá recuar um pouco a cada passada."},
    {id:"teto", g:"tecnica", label:"De cima para baixo", src:"tut-teto.mp4",
      cap:"Vassoura de teto no canto alto. O que cai vai para o chão, que se varre por último."},
    {id:"fundo", g:"tecnica", label:"Do fundo para a porta", src:"tut-fundo-porta.mp4",
      cap:"A varrição começa no canto mais longe da porta e vem na direção da saída."},
    {id:"e1920", g:"epoca", label:"Cerca de 100 anos atrás", src:"era-1920s.mp4",
      cap:"Não é filme de arquivo. Recria um terreiro brasileiro do começo do século 20, com vassoura de palha ou de galhos e piso de terra."},
    {id:"e1950", g:"epoca", label:"Anos 1950", src:"era-1950s.mp4",
      cap:"Não é filme de arquivo. Cozinha de meados do século, vassoura de sorgo achatada, piso de linóleo xadrez."},
    {id:"e1990", g:"epoca", label:"Anos 1990", src:"era-1990s.mp4",
      cap:"Não é filme de arquivo. Apartamento brasileiro dos anos 1990, vassoura de nylon colorida, cerâmica quadrada, TV de tubo ao fundo."},
    {id:"hoje", g:"epoca", label:"Hoje", src:"era-hoje.mp4",
      cap:"Uma varrição de hoje: piso de porcelanato, vassoura de cerdas macias, pá com borda de borracha. (O gato, como de costume, só observa.)"}
  ];
  const v=document.getElementById("vid");
  const cap=document.getElementById("cap");
  const tec=document.getElementById("tabs-tec");
  const epo=document.getElementById("tabs-epo");
  function play(id, auto=true){
    const c=clips.find(x=>x.id===id); if(!c) return;
    v.src=P+c.src; if(auto) v.play().catch(()=>{});
    cap.textContent=c.cap;
    document.querySelectorAll(".tabs button").forEach(b=>{
      b.setAttribute("aria-pressed", b.dataset.id===id ? "true":"false");
    });
  }
  function tabs(el, g){
    el.innerHTML=clips.filter(c=>c.g===g).map(c=>`<button type="button" data-id="${c.id}" aria-pressed="false">${c.label}</button>`).join("");
    el.querySelectorAll("button").forEach(b=>b.addEventListener("click",()=>play(b.dataset.id)));
  }
  tabs(tec,"tecnica"); tabs(epo,"epoca"); play("passadas", false);
})();
