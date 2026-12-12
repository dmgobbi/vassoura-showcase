(function(){
  const P = window.MEDIA_PREFIX || "../media/imagens/";
  const C = "/catalogo/";
  const results = {
    pelo: {
      slug:"vassoura-de-pelo", titulo:"Vassoura de pelo",
      kicker:"Você é suave — e não risca ninguém",
      texto:"Você entra num cômodo e a poeira fina já se entrega. Não precisa alarde, não precisa força: o seu jeito é denso, paciente, encostado no chão. Piso liso dorme tranquilo quando você passa. Se o mundo fosse um apartamento de porcelanato, ele pediria você pelo nome.",
      evite:"Só não te mandem para o quintal molhado. Cerdas macias não nasceram para folha e lama."
    },
    piacava: {
      slug:"vassoura-de-piacava", titulo:"Vassoura de piaçava",
      kicker:"Você é raiz brasileira de quintal",
      texto:"Tem gente que é de sala. Você é de sol, de cimento quente, de folha seca no fim da tarde. A piaçava é fibra de palmeira, tirada à mão, e carrega esse gosto de coisa que resolve o que a vassoura de dentro de casa não enfrenta. Se pedirem delicadeza extrema, você até tenta — mas o seu talento é o chão de verdade.",
      evite:"Porcelanato e madeira fina pedem outra colega. Você é forte demais para eles."
    },
    palha: {
      slug:"vassoura-de-palha", titulo:"Vassoura de palha",
      kicker:"Você é a clássica, da planta que existe só para isso",
      texto:"O sorgo-vassoura foi cultivado para virar você. Há um conforto nisso: não precisa fingir que é outra coisa. Amarela, familiar, presente na memória de muita casa brasileira, você varre com um equilíbrio de tradição e uso diário. Nem tão macia quanto a de pelo, nem tão brava quanto a de piaçava — e está tudo bem.",
      evite:"Lugar sempre molhado. Palha úmida guardada é convite a mofo."
    },
    edo: {
      slug:"edo-hoki", titulo:"Edo hōki",
      kicker:"Você é precisão com cabo de bambu",
      texto:"Enquanto outros cobrem área, você escolhe a passada certa. A edo hōki, a vassoura artesanal de Tóquio, é leve, equilibrada e feita para o tatame: ofício visível, costura alinhada, nenhum gesto a mais. Há humor em ser a pessoa que arruma o mundo em silêncio e ainda repara no ângulo da fibra.",
      evite:"O quintal e a água. O seu palco é o piso interno, bem tratado."
    },
    besom: {
      slug:"besom", titulo:"Besom de urze",
      kicker:"Você é folclore com os pés no jardim",
      texto:"Urze ou bétula, feixe redondo, cabo de pau: a besom britânica vive no jardim e no imaginário. Você gosta de história, de superstição, de um pouco de teatro — e ainda assim varre a folha de verdade. Se alguém mencionar bruxa, você sorri e aponta para o gramado, que é o seu trabalho de verdade.",
      evite:"Piso interno liso. Twig não foi feito para porcelanato."
    },
    gari: {
      slug:"vassoura-de-gari", titulo:"Vassoura de gari",
      kicker:"Você é espírito público, de rua e de manhã cedo",
      texto:"Enquanto a casa dorme, alguém já passou na calçada. Você tem essa vocação: o que é de todos também é seu problema. A vassoura de gari leva a piaçava mais grossa para a sarjeta, a praça, o piso que o sapato do mundo inteiro atravessa. Não é glamour. É serviço — e você gosta disso.",
      evite:"A sala de estar. Rua é rua; dentro de casa há ferramentas mais finas."
    },
    mao: {
      slug:"vassourinha-de-mao", titulo:"Vassourinha de mão",
      kicker:"Você é o detalhe que a vassoura grande não vê",
      texto:"Bancada, degrau, trilho de janela, o migalha atrás do jarro: o seu território é pequeno e inegociável. Enquanto os outros discutem o cômodo inteiro, você já resolveu o canto. Há uma comédia nisso — parecer menor e ser indispensável.",
      evite:"O chão da casa inteira. Para isso existe cabo comprido."
    },
    vao: {
      slug:"vassourao", titulo:"Vassourão",
      kicker:"Você cobre em uma passada o que outros fazem em dez",
      texto:"Área grande te agrada. Garagem, galpão, quadra, o pátio que não acaba: o vassourão existe porque alguém precisava de uma base larga e de menos paciência para o metro quadrado. Você não é minúcia. Você é amplitude — com o risco cômico de querer varrer o mundo inteiro de uma vez.",
      evite:"Cômodo pequeno e piso delicado. Lá, a sua largura atrapalha."
    }
  };
  const qs = [
    {q:"Sábado de manhã, o que te dá mais satisfação?",
     o:[
      {t:"Deixar um cômodo interno impecável, poeira fina inclusive.", s:{pelo:2,palha:1,edo:1}},
      {t:"Enfrentar o quintal, a calçada, as folhas — o que estiver ao sol.", s:{piacava:2,vao:1,gari:1}},
      {t:"Cuidar de um canto minúsculo que ninguém notou.", s:{mao:2,pelo:1}},
      {t:"Transformar a faxina numa cena: música, história, um pouco de rito.", s:{besom:2,palha:1}}
    ]},
    {q:"Seu jeito de trabalhar parece mais com:",
     o:[
      {t:"Silêncio e precisão. Quase não se ouve.", s:{edo:2,pelo:1}},
      {t:"Firme, direto, resolve o que está na frente.", s:{piacava:2,gari:1}},
      {t:"Cobre muito chão, depressa.", s:{vao:2,gari:1}},
      {t:"Repara no fiapo. Demora, mas não deixa resto.", s:{mao:2,edo:1,pelo:1}}
    ]},
    {q:"Qual estética te atrai mais?",
     o:[
      {t:"Cerdas macias, cabo de madeira, nada de riscar o piso.", s:{pelo:2,edo:1}},
      {t:"Fibra natural escura, cara de quintal brasileiro.", s:{piacava:2,palha:1}},
      {t:"Peça feita à mão, costura visível, cabo de bambu.", s:{edo:2,palha:1}},
      {t:"Feixe rústico de galhos, quase de conto.", s:{besom:2}}
    ]},
    {q:"Num grupo, você acaba sendo:",
     o:[
      {t:"Quem deixa a casa em ordem sem alarde.", s:{pelo:2,palha:1}},
      {t:"Quem vai para a rua e põe a mão no que é de todos.", s:{gari:2,piacava:1}},
      {t:"Quem conta a história e dá o tom da conversa.", s:{besom:2}},
      {t:"Quem assume a área grande para os outros cuidarem do detalhe.", s:{vao:2,mao:1}}
    ]},
    {q:"Se fosse uma ferramenta, o elogio que mais gostaria de ouvir é:",
     o:[
      {t:"“Não arranhou nada.”", s:{pelo:2,edo:1}},
      {t:"“Aguentou chuva, cimento e folha molhada.”", s:{piacava:2,gari:1}},
      {t:"“Resolveu o canto que a outra não alcançava.”", s:{mao:2}},
      {t:"“Em uma passada fez o serviço de dez.”", s:{vao:2}}
    ]},
    {q:"Viagem dos sonhos, no espírito da vassoura:",
     o:[
      {t:"Uma casa de madeira no Japão, tatame, silêncio.", s:{edo:2}},
      {t:"Quintal com pé de manga e café no fim da tarde.", s:{piacava:2,palha:1}},
      {t:"Urzes, pedra úmida e um jardim no Reino Unido.", s:{besom:2}},
      {t:"Uma avenida para deixar impecável de manhã cedo.", s:{gari:2,vao:1}}
    ]},
    {q:"Sua relação com tradição:",
     o:[
      {t:"Gosto do clássico de palha, da planta cultivada para isso.", s:{palha:2}},
      {t:"Tradição com ofício: amarrar, costurar, escolher a fibra.", s:{edo:2,piacava:1}},
      {t:"Tradição com mito: vassoura atrás da porta, história de bruxa.", s:{besom:2,palha:1}},
      {t:"Tradição de serviço: a rua limpa quando a cidade acorda.", s:{gari:2}}
    ]},
    {q:"Um defeito que você assume:",
     o:[
      {t:"Demoro porque quero cada canto perfeito.", s:{mao:2,edo:1}},
      {t:"Às vezes sou ríspido demais para o que é delicado.", s:{piacava:2,gari:1}},
      {t:"Sonho acordado no meio da tarefa.", s:{besom:2,palha:1}},
      {t:"Quero dar conta de uma área grande demais, sozinho.", s:{vao:2}}
    ]}
  ];

  const root = document.getElementById("quiz");
  let i = 0, scores = {}, history = [];

  function add(s){ for (const [k,v] of Object.entries(s)) scores[k]=(scores[k]||0)+v; }
  function sub(s){ for (const [k,v] of Object.entries(s)) scores[k]-=v; }
  function winner(){
    return Object.entries(scores).sort((a,b)=>b[1]-a[1] || a[0].localeCompare(b[0]))[0][0];
  }
  function foto(slug){
    const f = (window.VAS && VAS.fotos && VAS.fotos[slug]) || "";
    return f ? P+f : "";
  }
  function renderQ(){
    const step = qs[i];
    const pct = Math.round((i/qs.length)*100);
    root.innerHTML = `
      <div class="quiz__bar" aria-hidden="true"><span style="width:${pct}%"></span></div>
      <p class="quiz__step">Pergunta ${i+1} de ${qs.length}</p>
      <h2 id="qh">${step.q}</h2>
      <ul class="opts" role="list">
        ${step.o.map((o,j)=>`<li><button type="button" data-i="${j}">${o.t}</button></li>`).join("")}
      </ul>
      <div class="quiz__nav">
        ${i?`<button type="button" class="btn btn--ghost" id="back">Voltar</button>`:""}
      </div>`;
    root.querySelectorAll(".opts button").forEach(b=>b.addEventListener("click", ev=>{
      const opt = step.o[+ev.currentTarget.dataset.i];
      history.push(opt.s); add(opt.s); i++;
      if(i>=qs.length) renderR(); else renderQ();
    }));
    const back=document.getElementById("back");
    if(back) back.addEventListener("click", ()=>{ const s=history.pop(); if(s) sub(s); i--; renderQ(); });
  }
  function renderR(){
    const id = winner();
    const r = results[id];
    const src = foto(r.slug);
    const share = `Eu sou a ${r.titulo} no quiz da vassoura.com.br — e você?`;
    root.innerHTML = `
      <article class="result">
        ${src?`<img src="${src}" alt="${r.titulo}." width="800" height="800">`:""}
        <div class="result__body">
          <p class="result__kicker">${r.kicker}</p>
          <h2>Você é a ${r.titulo}</h2>
          <p>${r.texto}</p>
          <p>${r.evite}</p>
          <p>Isso é brincadeira: não é teste psicológico, não é avaliação de produto e não substitui uma escolha prática. Se o que você precisa é vassoura de verdade para o seu piso, faça o <a href="vassoura-ideal.html">quiz da vassoura ideal</a> ou leia a ficha no <a href="${C}${r.slug}">catálogo</a>.</p>
          <div class="share btns">
            <a class="btn" href="${C}${r.slug}">Ver no catálogo</a>${(window.LOJA_TIPOS||{})[r.slug]?`<a class="btn btn--ghost" href="/loja?tipo=${r.slug}">Comprar uma parecida</a>`:""}
            <button type="button" class="btn btn--ghost" id="copy">Copiar resultado</button>
            <button type="button" class="btn btn--ghost" id="again">Refazer o quiz</button>
          </div>
        </div>
      </article>`;
    document.getElementById("again").onclick=()=>{i=0;scores={};history=[];renderQ();};
    document.getElementById("copy").onclick=async ev=>{
      try{ await navigator.clipboard.writeText(share+" /jogos/qual-vassoura-voce-seria"); ev.target.textContent="Copiado"; }
      catch{ ev.target.textContent="Copie: "+share; }
    };
  }
  renderQ();
})();
