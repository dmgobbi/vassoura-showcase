"""/redes: onde seguir a vassoura. Só contas que existem (content/redes.json); atualizar com tools/sync_redes.py."""
from vsite.config import esc
from vsite import redes

_NOMES = ' e '.join(c['nome'] for c in redes.CONTAS)

def _conta(c):
    return (f'<li class="soc__big"><a class="soc__card" href="{esc(c["url"])}" rel="me noopener">{redes.icon(c["rede"], 32)}'
            f'<span class="soc__nome">{esc(c["nome"])}</span><span class="soc__handle">@{esc(c["handle"])}</span><span class="soc__go">Seguir</span></a></li>')

def _post(d):
    nomes = {c['rede']: c['nome'] for c in redes.CONTAS}
    links = ' · '.join(f'<a href="{esc(u)}" rel="noopener">{esc(nomes[r])}</a>' for r, u in d['links'].items() if r in nomes)
    tipo = 'Vídeo' if d.get('video') else 'Imagem'
    return (f'<li class="soc__post"><figure><img src="/img/redes/{d["id"]}.webp" width="480" height="600" loading="lazy" decoding="async" alt="">'
            f'<figcaption><span class="soc__tipo">{tipo} · {d["quando"][8:10]}/{d["quando"][5:7]}/{d["quando"][:4]}</span>{esc(d["titulo"])}</figcaption></figure>'
            f'<p class="soc__ver">Ver em {links}</p></li>')

HTML = ('<section class="section"><div class="wrap"><h2 class="h2" id="contas">Onde seguir</h2>'
        f'<p>A vassoura está no {_NOMES}, com três publicações por dia: vassouras com olhos, opinião e muito serviço, mais o que aprendemos de verdade sobre elas. '
        'Cada publicação leva de volta para uma página do site.</p>'
        f'<ul class="soc__list soc__list--big">{"".join(_conta(c) for c in redes.CONTAS)}</ul></div></section>'
        '<section class="section section--rule"><div class="wrap"><h2 class="h2" id="ultimas">Últimas publicações</h2>'
        '<p>As imagens e os vídeos são ilustrações. Toque numa publicação para abrir a original na rede.</p>'
        f'<ul class="soc__posts">{"".join(_post(d) for d in redes.POSTS)}</ul></div></section>'
        '<section class="section section--rule"><div class="wrap"><h2 class="h2" id="outras">E as outras redes?</h2>'
        '<p>Só listamos aqui as contas que já existem e estão no ar. Quando a vassoura chegar a outra rede, o endereço aparece nesta página e no rodapé de todas as páginas.</p></div></section>')

_TITLE = f'Siga a vassoura: {_NOMES} do vassoura.com.br' if redes.CONTAS else 'Siga a vassoura'
_LEAD = f'{_NOMES} do vassoura.com.br, com as últimas publicações.' if redes.CONTAS else 'As últimas publicações do vassoura.com.br.'
_LIST_NAME = 'Onde seguir o vassoura.com.br' if len(redes.CONTAS) <= 1 else 'Redes do vassoura.com.br'

PAGE = dict(path='/redes', crumb='Redes', img='des-vassoura-danca', order=34, toc=False, meta='Redes', foot='Sobre', kind='page',
            title=_TITLE,
            h1='Siga a vassoura',
            desc=f'Onde seguir o vassoura.com.br: {_NOMES}, com as últimas publicações. Três vezes por dia, vassouras com olhos, opinião e muito serviço.',
            lead=_LEAD,
            html=HTML,
            extra_ld=[{'@type': 'ItemList', 'name': _LIST_NAME, 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'url': c['url'], 'name': c['nome']} for i, c in enumerate(redes.CONTAS)]}])
