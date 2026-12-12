"""Audio tracks served under /audio/. src = master file in /workspace/vassoura-audio."""
from vsite.config import AUDIO_SRC
A = AUDIO_SRC
MUSICAS = [
    dict(slug='vassoura-com-br', nome='vassoura.com.br', estilo='Pop brasileiro, canção-título', src=f'{A}/musicas/00-vassoura-com-br/vassoura-com-br.mp3', letra=f'{A}/musicas/00-vassoura-com-br/letra.txt',
         texto='A canção-título do site. Pop brasileiro de refrão cantável. As primeiras palavras cantadas são «Vassoura ponto com ponto bê erre», e o domínio volta em cada refrão.'),
    dict(slug='hino-da-vassoura', nome='Hino da Vassoura', estilo='Frevo', src=f'{A}/musicas/01-hino-da-vassoura/hino-da-vassoura.mp3', letra=f'{A}/musicas/01-hino-da-vassoura/letra.txt',
         texto='Um frevo novo, com metais e passo rápido, sobre o cabo, a palha e o chão. Não é “Vassourinhas”: é um primo distante que pediu licença.'),
    dict(slug='forro-da-vassoura', nome='Forró da Vassoura', estilo='Forró pé-de-serra', src=f'{A}/musicas/03-forro-da-vassoura/forro-da-vassoura.mp3', letra=f'{A}/musicas/03-forro-da-vassoura/letra.txt',
         texto='Forró cômico na primeira pessoa: uma vassoura de piaçava disputa espaço com o rodo e o pano de chão.'),
    dict(slug='varrendo-a-casa', nome='Varrendo a Casa', estilo='Lo-fi', src=f'{A}/musicas/02-varrendo-a-casa/varrendo-a-casa.mp3', letra=f'{A}/musicas/02-varrendo-a-casa/letra.txt',
         texto='Uma canção lo-fi, sem pressa, para quem varre quando a casa já baixou a voz.'),
    dict(slug='jingle-vassoura-com-br', nome='Vinheta vassoura.com.br', estilo='Vinheta de 25 segundos', src=f'{A}/musicas/04-jingle-vassoura-com-br/jingle-vassoura-com-br.mp3', letra=f'{A}/musicas/04-jingle-vassoura-com-br/letra.txt',
         texto='A versão curta do gancho, para abrir vídeo ou página. A música inteira é a faixa principal.'),
]
VOZ = [
    dict(slug='01-atras-da-porta', nome='Atrás da porta', texto='Ofendido, não bravo. A simpatia de afastar visita o deixou de sentinela, cabo torto, cerdas no rodapé.'),
    dict(slug='02-robo-aspirador', nome='O robô aspirador', texto='Chegou um prato com roda. Ele faz o piso liso. O canto da parede, o capacho e a folha seca continuam sendo território da piaçava.'),
    dict(slug='03-historia-da-piacava', nome='História da piaçava', texto='Antes do cabo, havia uma palmeira no litoral. Depois veio o chão, que ele descreve como uma universidade, com glitter de aniversário no currículo.'),
    dict(slug='04-sermao-das-supersticoes', nome='Sermão das superstições', texto='Ele não afasta visita nem varre alma para a rua. Varre pó. A reunião de família, segundo ele, se resolve com café e horário de ônibus. As crenças de verdade estão em <a href="/supersticoes-com-vassoura">superstições com vassoura</a>.'),
    dict(slug='05-conselho-de-quem-varre', nome='Conselho de quem varre', texto='Do fundo do cômodo até a pá. Não espalhar. Não usar a vassoura de rodo. Lavar as cerdas e deixar secar de cabeça para baixo.'),
    dict(slug='06-o-cabo-de-madeira', nome='O cabo de madeira', texto='As pessoas olham as cerdas. O cabo, com a marca da mão, é quem segura o mundo, e às vezes vai parar atrás da geladeira.'),
    dict(slug='07-fantasia-de-bruxa', nome='Fantasia de bruxa', texto='Em outubro o promovem a transporte aéreo. Ele não voa: raspa. A única bruxaria, no relato dele, é sumir com a areia da entrada.'),
    dict(slug='08-o-prego-na-parede', nome='O prego na parede', texto='Quando o dia acaba, o sofá dele é um prego na área de serviço, cerdas para baixo. Não pede elogio. Pede que o chamem amanhã.'),
]
for v in VOZ:
    v['src'] = f'{A}/voz/{v["slug"]}.mp3'; v['letra'] = f'{A}/voz/{v["slug"]}.txt'
