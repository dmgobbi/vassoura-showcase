"""Shared HTML components and registries used by every section."""
import re
from vsite.config import TODAY, TODAY_BR, esc
from vsite.content import G3_ORDER, GROUPS, NEWG
from vsite.media import VIDS, picture
OLD_GUIDES = {  # slug: (h1-ish title for cards, card text, image)
 'tipos-de-vassoura': ('Tipos de vassoura','Pelo, nylon, piaçava, palha, vassourão, borracha e de teto: para que serve cada uma.','lineup'),
 'como-escolher-vassoura': ('Como escolher uma vassoura','Piso, cerdas, cabo e base: quatro perguntas antes de comprar.','vassouras-penduradas'),
 'como-limpar-vassoura': ('Como limpar e guardar a vassoura','Tirar cabelo, lavar, secar sem deformar e guardar pendurada.','lavar-vassoura'),
 'cabo-de-vassoura': ('Cabo de vassoura: tamanho, rosca e como trocar','Tamanhos, rosca universal, madeira ou metal, e o que fazer quando quebra.','close-rosca'),
 'vassoura-boa-e-vassoura-ruim': ('A vassoura boa e a vassoura ruim','Por que tanta casa brasileira tem duas vassouras, e como montar o par certo.','uso-cozinha'),
 'vassoura-emborrachada': ('Vassoura emborrachada vale a pena?','Ótima para pelo de pet, tapete e água; fraca para poeira fina.','vassoura-emborrachada'),
 'vassoura-para-pelo-de-pet': ('Vassoura para pelo de cachorro e gato','Qual usar no tapete, no piso liso e no sofá, e como varrer sem espalhar.','uso-pet'),
 'vassoura-que-nao-levanta-poeira': ('Qual vassoura não levanta poeira','O tipo de cerda e o jeito de varrer que seguram o pó no chão.','close-cerdas-pelo'),
 'como-recuperar-cerdas': ('Como recuperar as cerdas tortas da vassoura','Água morna, alinhar e secar pendurada; e quando não tem jeito.','cerdas-tortas'),
 'vassoura-atras-da-porta': ('Vassoura atrás da porta: o que significa','A simpatia da visita que não vai embora e outras crenças com vassoura.','atras-da-porta'),
}
GUIDE_ORDER = ['tipos-de-vassoura','vassoura-de-pelo-ou-nylon','vassoura-de-piacava','vassoura-para-porcelanato','como-escolher-vassoura','como-varrer-a-casa',
 'como-limpar-vassoura','cabo-de-vassoura','vassoura-boa-e-vassoura-ruim','vassoura-magica','kit-vassoura-pa-e-rodo','quanto-custa-uma-vassoura','vassoura-emborrachada',
 'vassoura-para-pelo-de-pet','vassoura-que-nao-levanta-poeira','como-recuperar-cerdas','vassoura-mop-rodo-ou-robo','vassoura-de-bruxa','vassoura-atras-da-porta'] + G3_ORDER
SPEC_GUIDES = {}  # cards for guides declared in content/paginas_novas (filled by sections.specs.register_cards)
def guide_card(slug):
    if slug in SPEC_GUIDES: return SPEC_GUIDES[slug]
    if slug in NEWG: g = NEWG[slug]; return g['h1'], g['card'], g['img']
    return OLD_GUIDES[slug]

# Figures to add in old pages: page file -> list of (h2 id or 'top', image key, caption, kind)
OLD_FIGS = {
 'guias/tipos-de-vassoura.html': [('top','lineup',None),('pelo','vassoura-de-pelo','Vassoura de pelo.'),('nylon','vassoura-de-nylon','Vassoura de nylon.'),('piacava','vassoura-de-piacava','Vassoura de piaçava.'),
   ('palha','vassoura-de-palha','Vassoura de palha de sorgo.'),('vassourao','vassourao','Vassourão de base larga.'),('borracha','vassoura-emborrachada','Vassoura de cerdas de borracha.'),('teto','vassoura-de-teto','Vassoura de teto.')],
 'guias/como-escolher-vassoura.html': [('top','vassouras-penduradas',None),('cerdas','close-nylon',None),('cabo','close-rosca',None)],
 'guias/como-limpar-vassoura.html': [('top','lavar-vassoura',None),('cabelo','pente-cerdas',None),('secar','secando-sol',None),('guardar','guardar-pendurada',None)],
 'guias/cabo-de-vassoura.html': [('top','close-rosca',None),('material','fabrica-cabos',None)],
 'guias/vassoura-boa-e-vassoura-ruim.html': [('top','uso-cozinha',None),('ruim','uso-quintal',None)],
 'guias/vassoura-emborrachada.html': [('top','vassoura-emborrachada',None),('onde-funciona','uso-pet','vid')],
 'guias/vassoura-para-pelo-de-pet.html': [('top','uso-pet',None)],
 'guias/vassoura-que-nao-levanta-poeira.html': [('top','close-cerdas-pelo',None),('como','uso-porcelanato','vid')],
 'guias/como-recuperar-cerdas.html': [('top','cerdas-tortas',None),('agua-morna','lavar-vassoura',None)],
 'guias/vassoura-atras-da-porta.html': [('top','atras-da-porta',None)],
 'como-a-vassoura-e-feita.html': [('materiais','fabrica-cerdas-pet',None),('fabrica','fabrica-bases',None),('piacava','fabrica-piacava-feixes','vid'),('piacava','piacava-palmeira',None),('industria','fabrica-amarrando','vid'),('historia','fabrica-costura',None),('historia','sorgo-campo',None)],
 'anatomia-da-vassoura.html': [('medidas','anatomia',None)],
 'vassouras-do-mundo.html': [('t-BR','vassoura-de-piacava',None),('t-JP','edo-hoki',None),('t-PH','walis-tingting',None),('t-VN','chi-dot',None),('t-CN','vassoura-das-pradarias',None),('t-IT','scopa-di-saggina',None),('t-US','vassoura-de-palha','Vassoura de sorgo achatada, formato atribuído aos Shakers.')],
 'glossario.html': [('letra-p','close-piacava',None)],
}
PAGE_IMG = {'index':'hero','guias':'vassouras-penduradas','anatomia-da-vassoura':'anatomia','como-a-vassoura-e-feita':'fabrica-amarrando','glossario':'close-nylon',
 'perguntas':'pente-cerdas','privacidade':'guardar-pendurada','para-marcas':'lineup','vassouras-do-mundo':'edo-hoki','catalogo':'lineup','galeria':'lineup'}

def fix_links(h):
    def rep(m):
        q, url = m.group(1), m.group(2)
        if re.match(r'(https?:|mailto:|#|/)', url): return m.group(0)
        path, _, frag = url.partition('#')
        path = re.sub(r'^(\.\./|\./)+', '', path)
        if path in ('index.html', ''): new = '/'
        else: new = '/' + re.sub(r'\.html$', '', path)
        if frag: new += '#' + frag
        return f'{q}="{new}"'
    return re.sub(r'(href|src)="([^"]*)"', rep, h)

def strip_old_more(h):
    return re.sub(r'<section class="section section--rule" aria-labelledby="h-mais">.*?</section>', '', h, flags=re.S)

def insert_after_h2(h, hid, block):
    if hid == 'top':
        i = h.find('<article class="prose">')
        if i < 0: i = h.find('<article')
        if i < 0: return h
        j = h.find('</p>', i)
        j = j + 4 if j > 0 else h.find('>', i) + 1
        return h[:j] + block + h[j:]
    m = re.search(rf'<h2 [^>]*id="{re.escape(hid)}"[^>]*>.*?</h2>', h, flags=re.S)
    if not m: m = re.search(rf'<[a-z]+ [^>]*id="{re.escape(hid)}"[^>]*>', h)
    if not m: print('  !! no anchor', hid); return h
    k = m.end()
    p = re.match(r'\s*<p[ >].*?</p>', h[k:], flags=re.S)
    if p: k += p.end()
    return h[:k] + block + h[k:]

def extract_faq(h):
    out = []
    for m in re.finditer(r'<dl class="qa">(.*?)</dl>', h, flags=re.S):
        for q, a in re.findall(r'<dt>(.*?)</dt>\s*<dd>(.*?)</dd>', m.group(1), flags=re.S):
            a = re.sub(r'<a [^>]*>(Saiba mais|Ler o guia)</a>', '', a)
            out.append((re.sub('<[^>]+>', '', q).strip(), re.sub(r'\s+', ' ', re.sub('<[^>]+>', '', a)).strip()))
    for q, a in re.findall(r'<details class="faq__item"[^>]*><summary>(.*?)</summary><div class="faq__a"><p>(.*?)</p>', h, flags=re.S):
        out.append((re.sub('<[^>]+>', '', q), re.sub('<[^>]+>', '', a)))
    return out

def crumbs_html(cr):
    parts = []
    for i, (n, u) in enumerate(cr):
        if i == len(cr) - 1: parts.append(f'<span aria-current="page">{esc(n)}</span>')
        else: parts.append(f'<a href="{u}">{esc(n)}</a>')
    return '<nav class="crumbs" aria-label="Você está aqui">' + '<span aria-hidden="true">/</span>'.join(parts) + '</nav>'

def qa_html(faq):
    if not faq: return ''
    return '<section aria-labelledby="perguntas"><h2 id="perguntas">Perguntas rápidas</h2><dl class="qa">' + ''.join(f'<dt>{esc(q)}</dt><dd>{esc(a)}</dd>' for q, a in faq) + '</dl></section>'
def fontes_html(f):
    if not f: return ''
    return '<section class="sources" aria-labelledby="fontes"><h2 id="fontes">Fontes</h2><ol>' + ''.join(f'<li><a href="{esc(u)}" rel="noopener">{esc(n)}</a></li>' for n, u in f) + '</ol></section>'
def toc_html(h, title='Neste guia'):
    items = re.findall(r'<h2 id="([^"]+)"[^>]*>(.*?)</h2>', h, flags=re.S)
    items = [(i, re.sub('<[^>]+>', '', t)) for i, t in items if i not in ('h-toc',)]
    if len(items) < 3: return ''
    return f'<nav class="toc" aria-labelledby="h-toc"><h2 id="h-toc" class="toc__title">{title}</h2><ol>' + ''.join(f'<li><a href="#{i}">{esc(t)}</a></li>' for i, t in items) + '</ol></nav>'

def guide_cards_html(slugs, title='Outros guias', hid='h-mais'):
    lis = []
    for s in slugs:
        t, d, im = guide_card(s)
        lis.append(f'<li class="gcard"><a href="/guias/{s}">{picture(im, "", sizes="(min-width: 900px) 280px, 50vw", cls="gcard__img")}<span class="gcard__t">{esc(t)}</span></a><p>{esc(d)}</p></li>')
    return f'<section class="section section--rule" aria-labelledby="{hid}"><div class="wrap"><h2 id="{hid}" class="h2">{title}</h2><ul class="gcards">' + ''.join(lis) + '</ul></div></section>'

def related_for(slug):
    i = GUIDE_ORDER.index(slug)
    return [GUIDE_ORDER[(i + k) % len(GUIDE_ORDER)] for k in range(1, 7)]

def phead(cr, h1, lead, meta=None, field=False, side=''):
    m = f'<p class="phead__meta">{meta}</p>' if meta else ''
    if side:
        return f'<header class="phead{" phead--field" if field else ""}"><div class="wrap phead__split"><div>{crumbs_html(cr)}<h1 class="display display--page">{esc(h1)}</h1><p class="lead">{esc(lead)}</p>{m}</div>{side}</div></header>'
    return f'<header class="phead{" phead--field" if field else ""}"><div class="wrap">{crumbs_html(cr)}<h1 class="display display--page">{esc(h1)}</h1><p class="lead">{esc(lead)}</p>{m}</div></header>'

def meta_line(kind='Guia', date=TODAY, br=TODAY_BR):
    return f'{kind} · atualizado em <time datetime="{date}">{br}</time>'

DUREZA = ['sem cerdas', 'muito macia', 'macia', 'média', 'firme', 'dura']
def meter(n):
    return f'<span class="meter" aria-label="Dureza das cerdas: {DUREZA[n]}" title="Dureza das cerdas: {DUREZA[n]}">' + ''.join(f'<i class="{"on" if i < n else ""}"></i>' for i in range(5)) + f'<b>{DUREZA[n]}</b></span>'
def cat_card(c, sizes='(min-width: 1100px) 280px, (min-width: 700px) 33vw, 50vw'):
    pais = f'<span class="chip">{esc(c["pais"])}</span>' if c.get('pais') else ''
    return (f'<li class="ccard" data-g="{c["grupo"]}" data-n="{esc(c["nome"].lower())} {esc(c["aka"].lower())} {esc(c["piso"].lower())}"><a href="/catalogo/{c["slug"]}">'
            f'{picture(c["img"], c["nome"], sizes=sizes, cls="ccard__img")}<span class="ccard__body"><span class="ccard__g">{GROUPS[c["grupo"]]}{" · " + esc(c["pais"]) if c.get("pais") else ""}</span>'
            f'<span class="ccard__t">{esc(c["nome"])}</span><span class="ccard__d">{esc(c["resumo"])}</span>{meter(c["dureza"])}</span></a></li>')

VID_TOKEN = r'\{\{vid:([a-z0-9-]+)\|'
def vids_of(h, dedupe=True):
    ks = [k for k in re.findall(VID_TOKEN, h) if k in VIDS]
    return list(dict.fromkeys(ks)) if dedupe else ks
