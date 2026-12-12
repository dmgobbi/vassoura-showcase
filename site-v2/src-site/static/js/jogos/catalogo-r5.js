window.VAS = window.VAS || {};
VAS.CAT = "/catalogo/";
VAS.img = (file) => new URL("../media/imagens/" + file, document.currentScript.src).pathname.indexOf("/js/") >= 0
  ? "../media/imagens/" + file
  : "media/imagens/" + file;
/* Paths are resolved per page instead: VAS.media is set by each page. */
VAS.tipos = {
  "vassoura-de-pelo": {nome:"Vassoura de pelo", grupo:"casa", resumo:"A de dentro de casa: segura a poeira fina e não risca piso liso."},
  "vassoura-de-nylon": {nome:"Vassoura de nylon", grupo:"casa", resumo:"A de sempre do supermercado: firme na cozinha, útil na sala."},
  "vassoura-de-piacava": {nome:"Vassoura de piaçava", grupo:"externa", pais:"Brasil", resumo:"A brasileira de área externa, de fibra de palmeira."},
  "vassoura-de-palha": {nome:"Vassoura de palha", grupo:"casa", pais:"Brasil", resumo:"A tradicional de sorgo, fibra amarela cultivada para isso."},
  "vassourao": {nome:"Vassourão", grupo:"externa", resumo:"Base larga para área grande: garagem, galpão, calçada."},
  "vassoura-emborrachada": {nome:"Vassoura emborrachada", grupo:"especial", resumo:"Junta pelo de pet pelo atrito e ainda puxa água."},
  "mop-spray": {nome:"Mop spray", grupo:"especial", resumo:"Não varre: limpa úmido. Um dos produtos chamados de vassoura mágica."},
  "rodo": {nome:"Rodo", grupo:"especial", resumo:"Depois de varrer e lavar, puxa a água."},
  "vassoura-de-teto": {nome:"Vassoura de teto", grupo:"especial", resumo:"Para começar de cima: teias, cantos e o pó do alto."},
  "vassoura-de-galhos": {nome:"Vassoura de galhos", grupo:"especial", resumo:"A forma mais antiga, que o folclore europeu pôs na mão das bruxas."},
  "kit-vassoura-pa-e-rodo": {nome:"Kit vassoura, pá e rodo", grupo:"casa", resumo:"Três peças que combinam e ficam juntas na área de serviço."},
  "vassoura-de-gari": {nome:"Vassoura de gari", grupo:"externa", resumo:"A da limpeza urbana, com a piaçava mais grossa."},
  "vassourinha-de-mao": {nome:"Vassourinha de mão", grupo:"casa", resumo:"Para o que a grande não alcança: bancada, degrau, cantos."},
  "walis-tingting": {nome:"Walis tingting", grupo:"mundo", pais:"Filipinas", resumo:"Nervuras da folha de coqueiro, para o quintal."},
  "walis-tambo": {nome:"Walis tambo", grupo:"mundo", pais:"Filipinas", resumo:"A macia das casas filipinas, de capim-tigre seco."},
  "edo-hoki": {nome:"Edo hōki", grupo:"mundo", pais:"Japão", resumo:"A artesanal de Tóquio, leve, feita para tatame."},
  "choi-dot": {nome:"Chổi đót", grupo:"mundo", pais:"Vietnã", resumo:"A de capim do Vietnã, ainda amarrada à mão."},
  "scopa-di-saggina": {nome:"Scopa di saggina", grupo:"mundo", pais:"Itália", resumo:"A de sorgo achatada da Itália, prima da palha brasileira."},
  "besom": {nome:"Besom de urze", grupo:"mundo", pais:"Reino Unido", resumo:"A de jardim britânica, de urze ou bétula."},
  "vassoura-das-pradarias": {nome:"Vassoura das pradarias", grupo:"mundo", pais:"China", resumo:"Capim e sorgo do norte da China."},
  "vassoura-shaker": {nome:"Vassoura achatada de sorgo (Shaker)", grupo:"mundo", pais:"Estados Unidos", resumo:"O formato achatado e costurado que virou padrão."},
  "escoba-de-raiz": {nome:"Escoba de raíz (zacatón)", grupo:"mundo", pais:"México", resumo:"Feita de raiz de capim, dura e resistente."},
  "shuro-hoki": {nome:"Shuro-bōki", grupo:"mundo", pais:"Japão", resumo:"Fibra de palmeira japonesa, macia, que segura o pó fino."},
  "take-boki": {nome:"Take-bōki", grupo:"mundo", pais:"Japão", resumo:"Galhos de bambu dos jardins e templos."},
  "vassoura-de-bambu": {nome:"Vassoura de bambu chinesa", grupo:"mundo", pais:"China", resumo:"O grande feixe que varre ruas, parques e pátios."},
  "bitjaru": {nome:"Bitjaru", grupo:"mundo", pais:"Coreia", resumo:"A curta coreana: sorgo na cozinha, junco no quarto."},
  "phool-jhaadu": {nome:"Phool jhaadu", grupo:"mundo", pais:"Índia", resumo:"A macia de capim, curta, comprada nova no Dhanteras."},
  "igbale": {nome:"Igbale", grupo:"mundo", pais:"Nigéria", resumo:"Feixe curto de nervuras de palmeira, sem cabo."},
  "vassoura-de-palma": {nome:"Vassoura de palma marroquina", grupo:"mundo", pais:"Marrocos", resumo:"Vassoura de mão de folha de palmeira, cabo trançado."},
  "venik": {nome:"Vénik", grupo:"mundo", pais:"Rússia", resumo:"A curta da casa russa; a da rua, de cabo longo, é a metlá."}
};
VAS.fotos = {
  "vassoura-de-piacava": "j5-piacava-960.webp",
  "edo-hoki": "j5-edo-hoki-960.webp",
  "walis-tingting": "j5-walis-tingting-960.webp",
  "igbale": "j5-igbale-960.webp",
  "phool-jhaadu": "j5-phool-jhaadu-960.webp",
  "besom": "j5-besom-960.webp",
  "take-boki": "j5-take-boki-960.webp",
  "vassoura-de-palha": "j5-palha-960.webp"
};
