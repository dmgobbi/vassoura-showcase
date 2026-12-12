"""Mídia de terceiros: imagens copiadas de outros sites (com crédito) e vídeos incorporados com capa clicável.

Tokens no HTML das páginas: {{xi:chave|legenda}} (imagem do manifesto content/midia_externa.py) e {{xv:chave}}
(vídeo do YouTube ou Bilibili). O iframe só é criado quando a pessoa toca na capa (XV_JS), então a página não
carrega nada do YouTube/Bilibili antes disso. Sem JS, a capa é um link para o vídeo.
"""
import os, re
from PIL import Image
from vsite.config import STATIC, esc
from content.midia_externa import IMAGENS, VIDEOS

DIR = os.path.join(STATIC, 'img', 'cultura')
URL = '/img/cultura/'
PLAT = {'yt': ('YouTube', 'https://www.youtube.com/watch?v={}'), 'bili': ('Bilibili', 'https://www.bilibili.com/video/{}/')}
_dims = {}


def _dim(name):
    if name not in _dims:
        with Image.open(os.path.join(DIR, name)) as im: _dims[name] = im.size
    return _dims[name]


def thumb_name(v): return f'v-{v["tipo"]}-{v["id"]}.webp'


def check_manifest():
    """Every manifest entry has its file and every file has a manifest entry (so one image can be removed fast)."""
    have = set(os.listdir(DIR)) if os.path.isdir(DIR) else set()
    want = {k + '.webp' for k in IMAGENS} | {thumb_name(v) for v in VIDEOS.values()}
    if want - have: raise SystemExit(f'midia_externa: faltam arquivos em static/img/cultura: {sorted(want - have)}')
    if have - want: raise SystemExit(f'midia_externa: arquivos sem linha no manifesto content/midia_externa.py: {sorted(have - want)}')
    for k, m in IMAGENS.items():
        for f in ('fonte', 'arquivo', 'dono', 'licenca', 'site'):
            if not m.get(f): raise SystemExit(f'midia_externa: {k} sem {f}')


def credito(k):
    m = IMAGENS[k]
    return (f'<span class="credito">Imagem: {esc(m["dono"])}. Fonte: <a href="{esc(m["fonte"])}" rel="nofollow noopener">{esc(m["site"])}</a>'
            f' ({esc(m["licenca"])}).</span>')


def ximg(k, cap):
    w, h = _dim(k + '.webp')
    cls = ' media--alta' if h > w * 1.15 else ''
    return (f'<figure class="media media--ext{cls}"><img src="{URL}{k}.webp" width="{w}" height="{h}" alt="{esc(cap)}" loading="lazy" decoding="async">'
            f'<figcaption>{esc(cap)} {credito(k)}</figcaption></figure>')


def xvid(k):
    v = VIDEOS[k]; plat, link = PLAT[v['tipo']]; t = thumb_name(v); w, h = _dim(t)
    href = link.format(v['id'])
    return (f'<figure class="media media--ext media--xv"><a class="xv" href="{href}" data-xv="{v["tipo"]}" data-id="{esc(v["id"])}" '
            f'data-title="{esc(v["titulo"])}" rel="nofollow noopener">'
            f'<img src="{URL}{t}" width="{w}" height="{h}" alt="Capa do vídeo: {esc(v["titulo"])}" loading="lazy" decoding="async">'
            f'<span class="xv__play" aria-hidden="true"></span><span class="xv__sr">Assistir: {esc(v["titulo"])}</span></a>'
            f'<figcaption>{esc(v["titulo"])}. <span class="credito">Vídeo: {esc(v["canal"])}, no {plat}. Toque para carregar o player.</span></figcaption></figure>')


def fill(h):
    def ri(m):
        k = m.group(1)
        if k not in IMAGENS: raise SystemExit(f'midia_externa: imagem {k} não está no manifesto (token {{{{xi:{k}}}}})')
        return ximg(k, m.group(2))
    def rv(m):
        k = m.group(1)
        if k not in VIDEOS: raise SystemExit(f'midia_externa: vídeo {k} não está no manifesto')
        return xvid(k)
    if '{{xcreditos}}' in h: h = h.replace('{{xcreditos}}', creditos_html())
    h = re.sub(r'\{\{xi:([a-z0-9-]+)\|([^}]*)\}\}', ri, h)
    return re.sub(r'\{\{xv:([a-z0-9-]+)\}\}', rv, h)


def creditos_html():
    """The credits block: every hosted image with owner, source and license, plus the takedown note."""
    rows = ''.join(f'<li><a href="{URL}{k}.webp">{esc(k)}</a>: {esc(m["dono"])}. <a href="{esc(m["fonte"])}" rel="nofollow noopener">{esc(m["site"])}</a>, {esc(m["licenca"])}.</li>'
                   for k, m in IMAGENS.items())
    return ('<p class="nota-creditos"><strong>Imagens pertencem aos seus donos. Quer que a gente tire? Escreva para '
            '<a href="mailto:contato@vassoura.com.br">contato@vassoura.com.br</a> e removemos.</strong></p>'
            f'<ul class="creditos">{rows}</ul>'
            '<p>As capas dos vídeos são as miniaturas publicadas pelos próprios canais no YouTube e no Bilibili; os vídeos tocam no player oficial de cada plataforma, '
            'carregado só quando você toca na capa.</p>')


XV_JS = ('<script>document.addEventListener("click",e=>{const a=e.target.closest&&e.target.closest("a.xv");if(!a)return;e.preventDefault();'
         'const id=encodeURIComponent(a.dataset.id),src=a.dataset.xv==="bili"?"https://player.bilibili.com/player.html?bvid="+id+"&autoplay=1&high_quality=1"'
         ':"https://www.youtube-nocookie.com/embed/"+id+"?autoplay=1&rel=0&playsinline=1";const f=document.createElement("iframe");'
         'f.src=src;f.title=a.dataset.title||"Vídeo";f.loading="lazy";f.allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; fullscreen";'
         'f.allowFullscreen=true;f.referrerPolicy="strict-origin-when-cross-origin";f.className="xv__frame";a.replaceWith(f)})</script>')
