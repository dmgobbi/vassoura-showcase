"""Guide articles and the /guias hub."""
import re
from vsite.config import R3D, SITE, TODAY, TODAY_BR, esc
from vsite.content import NEWG
from vsite.media import VIDS, picture, video
from vsite.components import GUIDE_ORDER, guide_card, guide_cards_html, insert_after_h2, meta_line, phead, related_for
from vsite.model import add, article, PAGES



def build_articles():
    vid_map = {'vassoura-de-piacava': 'close-piacava', 'vassoura-para-porcelanato': 'uso-porcelanato', 'como-varrer-a-casa': None}
    for s, g in NEWG.items():
        vk = vid_map.get(s) if vid_map.get(s) in VIDS else None
        hook = (lambda b, vk=vk: insert_after_h2(b, re.findall(r'<h2 id="([^"]+)"', b)[1], video(vk))) if vk else None
        article('/guias/' + s, g, [('Início', '/'), ('Guias', '/guias'), (g['h1'], '/guias/' + s)], meta_line(), kind='guide', published=R3D,
                toc_title='Neste guia', single_doc_if_no_toc=False, body_hook=hook, after=guide_cards_html(related_for(s)),
                extra_video_ld=[vk] if vk else [], dedupe_video_ld=False)

def build_hub():
    cr = [('Início', '/'), ('Guias', '/guias')]
    main = phead(cr, 'Guias', 'Uma pergunta por página, respondida por completo. Escolher, usar, limpar, entender e contar a história da vassoura.', f'{len(GUIDE_ORDER)} guias · atualizado em <time datetime="{TODAY}">{TODAY_BR}</time>')
    lis = ''.join(f'<li class="gcard"><a href="/guias/{s}">{picture(guide_card(s)[2], "", sizes="(min-width: 900px) 280px, 50vw", cls="gcard__img")}<span class="gcard__t">{esc(guide_card(s)[0])}</span></a><p>{esc(guide_card(s)[1])}</p></li>' for s in GUIDE_ORDER)
    main += f'<section class="section"><div class="wrap"><ul class="gcards">{lis}</ul></div></section>'
    main += '<section class="section section--rule"><div class="wrap"><h2 class="h2">Para ir além</h2><ul class="list"><li><a href="/catalogo">Catálogo de vassouras</a><p>Todos os tipos, com cerdas, piso e cuidados.</p></li><li><a href="/anatomia-da-vassoura">Anatomia da vassoura</a><p>As seis partes, de cima para baixo.</p></li><li><a href="/como-a-vassoura-e-feita">Como a vassoura é feita</a><p>Do petróleo, da floresta e da palmeira até a prateleira.</p></li><li><a href="/vassoura-na-cultura">A vassoura na cultura brasileira</a><p>Frevo, política, simpatias e uma cidade.</p></li><li><a href="/perguntas">Perguntas sobre vassoura</a><p>Respostas curtas para as dúvidas mais comuns.</p></li><li><a href="/glossario">Glossário</a><p>Cada termo do mundo da vassoura.</p></li></ul></div></section>'
    il = {'@type': 'ItemList', 'name': 'Guias do vassoura.com.br', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'url': f'{SITE}/guias/{s}', 'name': guide_card(s)[0]} for i, s in enumerate(GUIDE_ORDER)]}
    add('/guias', 'Guias sobre vassoura: escolher, usar, limpar e entender | vassoura.com.br', 'Todos os guias do vassoura.com.br: tipos de vassoura, pelo ou nylon, piaçava, porcelanato, como varrer, limpar e guardar, cabo, preço, vassoura mágica, bruxa e simpatias.', main, 'Guias', cr, kind='collection', img='vassouras-penduradas', extra_ld=[il])
