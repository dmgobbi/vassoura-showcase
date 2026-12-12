(function(){
  const P = window.MEDIA_PREFIX || "../media/imagens/";
  const C = "/catalogo/";
  const qs = [
    {id:"piso", q:"Qual é o piso principal da sua casa?",
     o:[
      {id:"porcelanato", t:"Porcelanato, laminado, vinílico ou madeira lisa"},
      {id:"ceramica", t:"Cerâmica comum, de cozinha e sala"},
      {id:"misto", t:"Misto: piso liso dentro e cimento ou quintal fora"},
      {id:"cimento", t:"Cimento, garagem ou área externa lisa"},
      {id:"terra", t:"Terra, folhas, gramado ou terreiro"}
    ]},
    {id:"espaco", q:"Que espaço você precisa varrer com mais frequência?",
     o:[
      {id:"apto", t:"Apartamento ou casa pequena, só área interna"},
      {id:"casa", t:"Casa com quintal, calçada ou garagem"},
      {id:"grande", t:"Área grande: galpão, comércio, pátio amplo"},
      {id:"detalhes", t:"Sobretudo cantos, bancada, degraus, o carro"}
    ]},
    {id:"sujeira", q:"Qual é a sujeira que mais te incomoda?",
     o:[
      {id:"poeira", t:"Poeira fina, cabelo, o pó que voa"},
      {id:"cozinha", t:"Migalhas de cozinha, uso diário geral"},
      {id:"pet", t:"Pelo de cachorro ou gato"},
      {id:"folhas", t:"Folhas, terra, areia de quintal"},
      {id:"teto", t:"Teias, cantos altos, o pó do teto"}
    ]},
    {id:"umido", q:"Você também lida com água ou área molhada?",
     o:[
      {id:"seco", t:"Quase sempre seco: só varrer"},
      {id:"pet_umido", t:"Às vezes preciso puxar água ou pelo úmido"},
      {id:"lava", t:"Lavo o piso e preciso puxar a água depois"}
    ]},
    {id:"qtd", q:"Você aceita ter mais de uma peça?",
     o:[
      {id:"uma", t:"Queria resolver com uma só, se der"},
      {id:"duas", t:"Aceito o par clássico: uma de dentro e uma de fora"},
      {id:"kit", t:"Pode ser um kit (vassoura, pá e rodo)"}
    ]}
  ];
  const root = document.getElementById("quiz");
  let i=0, a={};
  function foto(slug){ const f=(VAS.fotos||{})[slug]; return f?P+f:""; }
  function decide(){
    const {piso,espaco,sujeira,umido,qtd} = a;
    let primary, secondary=null, extras=[], why=[];
    if(sujeira==="teto"){
      primary="vassoura-de-teto";
      why.push("Teias e o pó do alto vêm primeiro: a ordem é de cima para baixo, e a vassoura de teto existe para isso.");
      if(piso==="porcelanato") secondary="vassoura-de-pelo";
      else if(piso==="terra"||sujeira==="folhas") secondary="vassoura-de-piacava";
      else secondary="vassoura-de-nylon";
    } else if(espaco==="detalhes" && sujeira!=="folhas"){
      primary="vassourinha-de-mao";
      why.push("Para bancada, degrau e canto, a vassourinha de mão alcança o que a de cabo longo não pega.");
      if(piso==="porcelanato") secondary="vassoura-de-pelo";
      else if(piso!=="terra") secondary="vassoura-de-nylon";
    } else if(sujeira==="pet"){
      primary="vassoura-emborrachada";
      why.push("A emborrachada junta pelo de pet pelo atrito — o que a de cerdas comuns deixa escapar no tapete e no piso.");
      if(piso==="porcelanato") secondary="vassoura-de-pelo";
      else if(piso==="terra") secondary="vassoura-de-piacava";
    } else if(piso==="terra" || sujeira==="folhas"){
      primary = (espaco==="grande") ? "vassourao" : "vassoura-de-piacava";
      why.push(primary==="vassourao"
        ? "Área grande com folha e terra pede base larga: o vassourão cobre mais chão em cada passada."
        : "Quintal, terra e folha pedem a piaçava: fibra firme, feita para área externa.");
      if(espaco==="casa" || piso==="misto") secondary="vassoura-de-pelo";
    } else if(piso==="cimento"){
      primary = (espaco==="grande") ? "vassourao" : "vassoura-de-piacava";
      why.push("Cimento e garagem pedem cerdas mais firmes do que a vassoura de pelo.");
      if(espaco==="apto") { primary="vassoura-de-nylon"; why=["Área externa lisa, mas de uso mais interno: a de nylon dá conta sem ser tão macia quanto a de pelo."]; }
    } else if(piso==="porcelanato"){
      primary="vassoura-de-pelo";
      why.push("Piso liso (porcelanato, laminado, madeira) pede cerdas macias e densas, que seguram a poeira fina sem riscar.");
      if(espaco==="casa"||piso==="misto") secondary="vassoura-de-piacava";
    } else if(piso==="misto"){
      primary="vassoura-de-nylon";
      secondary="vassoura-de-piacava";
      why.push("Casa mista costuma ir bem com o par brasileiro: uma vassoura de dentro e uma de piaçava para o quintal.");
    } else {
      primary = (sujeira==="cozinha") ? "vassoura-de-nylon" : "vassoura-de-palha";
      if(sujeira==="poeira") primary="vassoura-de-pelo";
      why.push(primary==="vassoura-de-nylon"
        ? "Cerâmica e cozinha são o território clássico da vassoura de nylon, a de sempre do supermercado."
        : "A de palha cobre varrição leve em cerâmica com o caráter da fibra de sorgo.");
    }
    if(qtd==="uma" && secondary){
      extras.push("Você pediu uma só. Dá para viver com a principal, mas o par interno + externo existe exatamente porque uma vassoura boa de porcelanato sofre no quintal, e vice-versa. Veja o guia da vassoura boa e da ruim.");
    }
    if(qtd==="kit") extras.push("Um kit vassoura, pá e rodo resolve o combo do dia a dia interno: varrer, recolher e, depois de lavar, puxar a água.");
    if(umido==="lava") extras.push("Varrer vem antes do pano molhado. Depois de lavar, o rodo puxa a água. O mop spray limpa úmido — não substitui a vassoura na sujeira solta.");
    if(umido==="pet_umido" && primary!=="vassoura-emborrachada") extras.push("Para puxar água ou pelo úmido, a emborrachada (ou o rodo) entra como peça extra.");
    return {primary, secondary, why, extras};
  }
  function renderQ(){
    const step=qs[i];
    const pct=Math.round((i/qs.length)*100);
    root.innerHTML=`
      <div class="quiz__bar" aria-hidden="true"><span style="width:${pct}%"></span></div>
      <p class="quiz__step">Pergunta ${i+1} de ${qs.length}</p>
      <h2 id="qh">${step.q}</h2>
      <ul class="opts" role="list">
        ${step.o.map(o=>`<li><button type="button" data-id="${o.id}">${o.t}</button></li>`).join("")}
      </ul>
      <div class="quiz__nav">${i?`<button type="button" class="btn btn--ghost" id="back">Voltar</button>`:""}</div>`;
    root.querySelectorAll(".opts button").forEach(b=>b.addEventListener("click", ev=>{
      a[step.id]=ev.currentTarget.dataset.id; i++; if(i>=qs.length) renderR(); else renderQ();
    }));
    const back=document.getElementById("back");
    if(back) back.onclick=()=>{ i--; renderQ(); };
  }
  function card(slug, papel){
    const t=VAS.tipos[slug]; if(!t) return "";
    const src=foto(slug);
    return `<article class="result">
      ${src?`<img src="${src}" alt="${t.nome}." width="800" height="800">`:""}
      <div class="result__body">
        <p class="result__kicker">${papel}</p>
        <h2>${t.nome}</h2>
        <p>${t.resumo}</p>
        <p class="btns"><a class="btn" href="${C}${slug}">Ver no catálogo</a>${(window.LOJA_TIPOS||{})[slug]?` <a class="btn btn--ghost" href="/loja?tipo=${slug}">Ver opções na loja</a>`:""}</p>
      </div>
    </article>`;
  }
  function renderR(){
    const d=decide();
    const t=VAS.tipos[d.primary];
    root.innerHTML=`
      <p class="quiz__step">A sugestão, a partir dos guias do site</p>
      ${card(d.primary, "A principal")}
      ${d.secondary?card(d.secondary, "A companheira (o par interno + externo)"):""}
      <div class="prose">
        ${d.why.map(w=>`<p>${w}</p>`).join("")}
        ${d.extras.map(w=>`<p>${w}</p>`).join("")}
        <p>Isso é um ponto de partida, não um teste de laboratório e não uma indicação de marca. Nenhuma marca paga por posição. Para o raciocínio completo, leia <a href="/guias/como-escolher-vassoura">Como escolher uma vassoura</a> e <a href="/guias/vassoura-boa-e-vassoura-ruim">A vassoura boa e a vassoura ruim</a>.</p>
        <p>Se você queria só brincadeira de personalidade, o outro quiz é <a href="qual-vassoura-voce-seria.html">Qual vassoura você seria?</a>.</p>
        <p><button type="button" class="btn btn--ghost" id="again">Refazer o quiz</button></p>
      </div>`;
    document.getElementById("again").onclick=()=>{i=0;a={};renderQ();};
  }
  renderQ();
})();
