"""Media registry (IMG, VIDS, captions) and the media components: picture, figure, video, fill_figs."""
import re
from vsite.config import OUT, esc
from vsite.content import CAPS3, CATALOG, VCAPS3
from vsite import mediaproc as media
IMG = media.process_images(OUT)
VIDS = media.process_videos(OUT)

CAPS = {}  # image key -> default alt/caption
for c in CATALOG: CAPS[c['img']] = c['nome'] + '.'
CAPS.update({
 'hero':'Vassoura de cerdas macias em pé sobre fundo amarelo.', 'lineup':'Oito tipos de vassoura lado a lado sobre fundo amarelo.',
 'anatomia':'Vassoura doméstica inteira vista de cima: cabo, rosca, base e cerdas.', 'close-cerdas-pelo':'Fios finos e densos de uma vassoura de pelo.',
 'close-piacava':'Fibras de piaçava vistas de perto.', 'close-rosca':'Ponta rosqueada de um cabo de vassoura.', 'close-nylon':'Tufos de nylon cortados em ângulo.',
 'uso-porcelanato':'Vassoura de pelo juntando poeira em porcelanato.', 'uso-quintal':'Vassoura de piaçava varrendo folhas no quintal.',
 'uso-pet':'Vassoura de borracha juntando pelo de cachorro no tapete.', 'uso-calcada':'Vassourão varrendo calçada de pedra portuguesa.',
 'uso-banheiro':'Rodo puxando água no piso do banheiro.', 'guardar-pendurada':'Vassoura pendurada num gancho na área de serviço.',
 'atras-da-porta':'Vassoura de cabeça para baixo atrás da porta.', 'lavar-vassoura':'Vassoura de molho num balde com água e sabão.',
 'fabrica-piacava-feixes':'Fardos de piaçava secando ao sol no sul da Bahia.', 'fabrica-amarrando':'Mãos amarrando palha de sorgo no cabo da vassoura.',
 'fabrica-bases':'Bases de vassoura numa linha de tufagem.', 'sorgo-campo':'Plantação de sorgo-vassoura.', 'pa-e-vassoura-poeira':'Vassoura levando sujeira para a pá.',
 'fabrica-cerdas-pet':'Flocos de garrafa PET e carretéis de fio para cerdas.', 'fabrica-cabos':'Cabos de vassoura de madeira empilhados numa marcenaria.',
 'fabrica-costura':'Vassoura de palha sendo costurada numa prensa de madeira.', 'piacava-palmeira':'Piaçaveira com as fibras na base das folhas.',
 'uso-cozinha':'Vassoura varrendo migalhas no piso da cozinha.', 'uso-garagem':'Vassourão varrendo areia no piso da garagem.',
 'uso-teto':'Vassoura de teto alcançando uma teia no canto.', 'pente-cerdas':'Pente tirando cabelo das cerdas da vassoura.',
 'feira-vassouras':'Vassouras à venda numa feira livre.', 'secando-sol':'Vassoura lavada secando de cabeça para baixo no varal.',
 'bruxa-lua':'Vassoura de galhos sob a lua cheia.', 'porcelanato-close':'Cerdas macias deslizando sobre porcelanato.',
 'cerdas-tortas':'Cerdas tortas e cerdas alinhadas, lado a lado.', 'vassouras-penduradas':'Cinco vassouras penduradas em ganchos numa parede amarela.',
 'sorgo-feixes':'Feixes de sorgo-vassoura secando num galpão.', 'besom':'Besom de urze.', 'vassoura-de-bruxa':'Vassoura de galhos amarrados.',
})
CAPS.update(CAPS3)
VCAPS = {'hero':'Vassoura em pé sobre fundo amarelo.','uso-quintal':'Vassoura de piaçava varrendo folhas secas no quintal.','close-piacava':'Fibras de piaçava vistas de perto.',
 'uso-porcelanato':'Vassoura de pelo juntando poeira no porcelanato.','fabrica-amarrando':'Mãos amarrando palha de sorgo numa vassoura.','lineup':'Tipos de vassoura lado a lado.',
 'uso-pet':'Vassoura de borracha juntando pelo de cachorro no tapete.','fabrica-piacava-feixes':'Fardos de piaçava secando ao sol.'}
VCAPS.update(VCAPS3)

def picture(k, alt=None, sizes='(min-width: 900px) 680px, 100vw', eager=False, cls=''):
    m = IMG[k]; alt = esc(alt or CAPS.get(k, ''))
    ws = m['widths']; big = ws[-1]; mid = [w for w in ws if w <= 960][-1]
    h = round(m['h'] * big / m['w'])
    av = ', '.join(f'/img/{k}-{w}.avif {w}w' for w in ws); wb = ', '.join(f'/img/{k}-{w}.webp {w}w' for w in ws)
    load = 'fetchpriority="high" decoding="async"' if eager else 'loading="lazy" decoding="async"'
    return (f'<picture{" class=%s" % chr(34)+cls+chr(34) if cls else ""}><source type="image/avif" srcset="{av}" sizes="{sizes}"><source type="image/webp" srcset="{wb}" sizes="{sizes}">'
            f'<img src="/img/{k}-{mid}.webp" width="{big}" height="{h}" alt="{alt}" {load}></picture>')

def figure(k, cap=None, **kw):
    if k in VIDS and kw.pop('video', True) and k not in USED_VIDEO_ON_PAGE:
        pass
    cap = cap or CAPS.get(k, '')
    return f'<figure class="media">{picture(k, cap, **kw)}<figcaption>{esc(cap)}</figcaption></figure>'
USED_VIDEO_ON_PAGE = set()

def video(k, cap=None, eager=False):
    v = VIDS[k]; cap = cap or VCAPS.get(k, '')
    return (f'<figure class="media media--video"><video class="lazyvid" muted loop playsinline preload="none" poster="/vid/{k}.webp" width="{v["w"]}" height="{v["h"]}" aria-label="{esc(cap)}"'
            f'{" data-eager" if eager else ""}><source data-src="/vid/{k}.webm" type="video/webm"><source data-src="/vid/{k}.mp4" type="video/mp4"></video><figcaption>{esc(cap)}</figcaption></figure>')

def fill_figs(h):
    def rep(m):
        k, cap = m.group(1), m.group(2)
        if k not in IMG: return ''
        return figure(k, cap)
    h = re.sub(r'\{\{fig:([a-z0-9-]+)\|([^}]*)\}\}', rep, h)
    h = re.sub(r'\{\{vid:([a-z0-9-]+)\|([^}]*)\}\}', lambda m: video(m.group(1), m.group(2)) if m.group(1) in VIDS else '', h)
    if '{{x' in h:   # third-party images and click-to-play embeds (vsite/midia_externa.py)
        from vsite.midia_externa import fill as fill_externa
        h = fill_externa(h)
    return h
