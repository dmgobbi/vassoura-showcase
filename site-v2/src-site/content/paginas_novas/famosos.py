"""/famosos-e-vassouras (parody broom caricatures, no faces, plus sourced real moments) and /quem-varre (8 sweeping clips)."""
import os, re, html as _h
from vsite.config import SRC
from vsite.media import picture, video, VIDS

_src = open(os.path.join(SRC, 'content', 'fragmentos', 'famosos-e-vassouras.html'), encoding='utf-8').read()

def _fig(m):
    k, alt = 'famosos-' + m.group(1), _h.unescape(m.group(2))
    return picture(k, alt, sizes='(min-width: 900px) 220px, 45vw')
_body = re.sub(r'<img src="/img/famosos-([a-z]+)-broom\.jpg"[^>]*?alt="([^"]*)"[^>]*>', _fig, _src)
assert 'famosos-' in _body and '.jpg' not in _body.split('<h2 id="perguntas">')[0]

# FAQ and sources become the page model's faq/fontes (rendered with JSON-LD by article()).
_main, _rest = _body.split('<h2 id="perguntas">', 1)
_faq_html, _fontes_html = _rest.split('<h2 id="fontes">', 1)
_strip = lambda s: re.sub(r'\s+', ' ', _h.unescape(re.sub('<[^>]+>', '', s))).strip()
FAQ = [(_strip(q), _strip(a)) for q, a in re.findall(r'<h3>(.*?)</h3>\s*<p>(.*?)</p>', _faq_html, re.S)]
FONTES = []
for li in re.findall(r'<li>(.*?)</li>', _fontes_html, re.S):
    for i, (url, txt) in enumerate(re.findall(r'<a href="([^"]+)">(.*?)</a>', li)):
        if i == 0: FONTES.append((_strip(re.sub(r'<a href="[^"]+">(.*?)</a>', r'\1', li.split(' Também:')[0].split('; o gag')[0])), url))
        else: FONTES.append((_strip(txt), url))
_main = _main.replace('Não encontrei, em fonte jornalística ou de arquivo que eu pudesse apontar,', 'Não encontramos, em fonte jornalística ou de arquivo que pudéssemos apontar,')

VIDEOS = [
    ('varrer-traje-mansao', 'Um homem de smoking preto varre o mármore de uma mansão com vassoura de madeira escura e anel dourado, como se aquilo fosse reunião de diretoria. Personagem fictício.'),
    ('varrer-laje-favela', 'Uma mulher varre a laje no fim de tarde, com varal, caixa d’água e casario colorido ao fundo. Personagem fictícia.'),
    ('varrer-apartamento-chique', 'Uma jovem descalça varre um apartamento moderno com vista para o litoral, com vassoura de cabo fino. Personagem fictícia.'),
    ('varrer-sitio-fazenda', 'Um homem de chapéu de palha varre o terreiro com vassoura de palha, entre galinhas e a mangueira. Personagem fictício.'),
    ('varrer-escritorio', 'Um homem de óculos e camisa social varre o escritório depois do expediente. Personagem fictício.'),
    ('varrer-gari-rua', 'Uma gari de uniforme laranja varre a rua molhada ao amanhecer, ao lado de um contêiner amarelo. Personagem fictícia.'),
    ('varrer-varanda-idosa', 'Uma senhora de vestido floral varre devagar a varanda de madeira. Personagem fictícia.'),
    ('varrer-republica-dormitorio', 'Um rapaz varre o quarto bagunçado de uma república com vassoura plástica vermelha. Personagem fictício.'),
]
CAPS = {'r6-smoking': 'Homem de meia-idade com barba grisalha, de smoking preto, varre um chão de mármore branco com uma vassoura de cabo escuro e ferragem dourada, numa sala palaciana.',
        'r6-smoking-maos': 'Close das mãos e dos punhos do homem de smoking segurando a vassoura de madeira escura com anel dourado.',
        'r6-smoking-outro': 'Outro personagem, também de smoking, posa de frente ao pé de uma escadaria, segurando a vassoura.'}
for _k, _ in VIDEOS: assert _k in VIDS, _k
_fig2 = lambda k, cap: f'<figure class="media">{picture(k, CAPS[k], sizes="(min-width: 900px) 330px, 50vw")}<figcaption>{_h.escape(cap)}</figcaption></figure>'
_quem = ('<p>Vassoura não escolhe roupa, CEP nem idade. Oito cenas curtas de varrição, do mármore de mansão à laje, do terreiro ao escritório. '
         'Todas as pessoas são personagens fictícios; a técnica vale para qualquer um.</p>'
         '<h2 id="smoking">De smoking, no mármore</h2>' + video(*VIDEOS[0]) +
         '<div class="galeria galeria--duas">' + _fig2('r6-smoking', 'O mesmo homem do vídeo, no primeiro quadro: passada curta, vassoura rente ao chão.')
         + _fig2('r6-smoking-maos', 'As mãos dele e a vassoura de anel dourado, de perto.') + '</div>'
         + '<div class="galeria galeria--duas">' + _fig2('r6-smoking-outro', 'Outro personagem de smoking, em pose formal ao pé da escada. Não é o homem do vídeo.') + '</div>' +
         '<h2 id="outras-varreduras">Mais sete varreduras</h2><div class="galeria galeria--duas">' + ''.join(video(k, c) for k, c in VIDEOS[1:]) + '</div>'
         '<h2 id="o-que-elas-tem-em-comum">O que todas têm em comum</h2><ul>'
         '<li>Passadas curtas, puxando a sujeira na direção do corpo, sem bater a vassoura no chão.</li>'
         '<li>A sujeira vai para um monte só, que depois entra na pá.</li>'
         '<li>Vassoura de palha no terreiro, cerda macia no piso liso: o chão escolhe a vassoura.</li></ul>'
         '<p>O passo a passo com vídeo está em <a href="/guias/como-usar-uma-vassoura">como usar uma vassoura</a>, e a escolha da cerda em <a href="/guias/como-escolher-vassoura">como escolher vassoura</a>.</p>')

PAGES = [
    dict(path='/famosos-e-vassouras', crumb='Famosos e vassouras', img='famosos-mrbeast', order=40, foot='Brincar e ouvir',
         title='Famosos e vassouras: caricaturas de vassoura e momentos reais com fonte', h1='Famosos e vassouras',
         desc='Vassouras caricatas inspiradas em famosos, sem rosto de ninguém, e os momentos reais em que a vassoura apareceu na política e no esporte: Jânio em 1960, Doria em 2017, o AAP da Índia e o sweep.',
         lead='Doze vassouras fantasiadas, sem rosto de ninguém, e os casos em que uma vassoura de verdade entrou em campanha, estúdio ou vestiário, com link para a fonte.',
         html=_main, faq=FAQ, fontes=FONTES),
    dict(path='/quem-varre', crumb='Quem varre', img='r6-smoking', order=41, foot='Brincar e ouvir',
         title='Quem varre: oito cenas de varrição, do smoking à laje', h1='Quem varre',
         desc='Oito vídeos curtos de varrição com personagens fictícios: de smoking numa mansão, na laje, no terreiro, no escritório, na rua com a gari, na varanda e na república.',
         lead='Do smoking ao uniforme de gari, oito cenas de gente varrendo. A vassoura é a mesma ideia em todo lugar: passada curta e monte na pá.',
         html=_quem),
]
