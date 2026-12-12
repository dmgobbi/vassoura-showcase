"""/galeria."""
from vsite.config import TODAY, esc
from vsite.content import CATALOG, WORLD
from vsite.media import IMG, VIDS, figure, video
from vsite.components import phead
from vsite.model import add, PAGES
from content.galeria_novas import FOTOS as FOTOS_NOVAS, VIDEOS as VIDEOS_NOVOS


def _foto_nova(f):
    base = f'/img/galeria/{f["slug"]}'
    return (f'<figure class="media"><picture><source type="image/webp" srcset="{base}-480.webp 480w, {base}-960.webp 960w" '
            f'sizes="(min-width: 900px) 330px, 50vw">'
            f'<img src="{base}-960.webp" width="960" height="1200" alt="{esc(f["alt"])}" loading="lazy" decoding="async"></picture>'
            f'<figcaption>{esc(f["alt"])}</figcaption></figure>')


def _video_novo(v):
    base = f'/vid/galeria/{v["slug"]}'
    return (f'<article class="reel" id="{v["slug"]}"><div class="reel__vid">'
            f'<video controls playsinline preload="none" poster="{base}.webp" width="720" height="1280" aria-label="{esc(v["alt"])}">'
            f'<source src="{base}.mp4" type="video/mp4">Seu navegador não toca vídeo. <a href="{base}.mp4">Baixe o MP4</a>.</video></div>'
            f'<h3 class="reel__t">{esc(v["titulo"])}</h3></article>')


def _novas():
    casa = [f for f in FOTOS_NOVAS if f['grupo'] == 'casa']
    mundo = [f for f in FOTOS_NOVAS if f['grupo'] == 'mundo']
    h = '<h2 class="h2 h2--gal" id="videos-novos">Vídeos novos</h2><div class="reels">' + ''.join(_video_novo(v) for v in VIDEOS_NOVOS) + '</div>'
    h += '<h2 class="h2 h2--gal" id="casa-brasileira">Casa brasileira</h2><div class="gallery gallery--retrato">' + ''.join(_foto_nova(f) for f in casa) + '</div>'
    h += '<h2 class="h2 h2--gal" id="mundo-e-cosmos">Pelo mundo e pelo cosmos</h2><div class="gallery gallery--retrato">' + ''.join(_foto_nova(f) for f in mundo) + '</div>'
    return h



def build():
    cr = [('Início', '/'), ('Galeria', '/galeria')]
    groups = [('Tipos de vassoura', [c['img'] for c in CATALOG]), ('Vassouras em uso', ['uso-porcelanato','uso-cozinha','uso-quintal','uso-calcada','uso-garagem','uso-pet','uso-banheiro','uso-teto','pa-e-vassoura-poeira']),
              ('Detalhes', ['anatomia','close-cerdas-pelo','close-nylon','close-piacava','close-rosca','cerdas-tortas']),
              ('Como a vassoura é feita', ['piacava-palmeira','fabrica-piacava-feixes','sorgo-campo','sorgo-feixes','fabrica-amarrando','fabrica-costura','fabrica-cerdas-pet','fabrica-bases','fabrica-cabos']),
              ('Cuidados e casa', ['lavar-vassoura','pente-cerdas','secando-sol','guardar-pendurada','vassouras-penduradas','quintal-mangueira','cozinha-brasileira','vassoura-bebe','cabos-materiais']),
              ('Pelo mundo', [w['img'] for w in WORLD] + ['bambu-parque','andes-ichu','edo-hoki-loja','calcada-portuguesa','gari-brasil','feira-livre']),
              ('De perto', ['macro-pelo','macro-nylon-pontas','macro-nylon-flag','macro-sorgo','macro-borracha','macro-coco','macro-madeira-cabo','macro-rosca']),
              ('Laboratório', ['lab-amostras','lab-microscopio','micro-nylon','micro-piacava','micro-sorgo','micro-poeira','lab-flexao','lab-poeira','lab-luz-poeira','lab-corte-base','lab-balanca']),
              ('História e indústria', ['museu-vassoura-antiga','oficina-sec19','shaker-oficina','evolucao-vassouras','sorgo-colheita','piacava-colheita','fabrica-tufagem','fabrica-pet-fio','curling-gelo']),
              ('Cultura', ['atras-da-porta','vassoura-sal-porta','bruxa-lua','besom-voando-generico','vassoura-noite-janela','pular-vassoura','cinema-generico','feira-vassouras','besom'])]
    groups += [('Vassouras do mundo, em cores', [k for k in ('br-neon','cn-plastico','ru-banya','se-kvast','de-besen','it-saggina','ph-tingting','in-jhaadu','ma-doum','vn-long-ga')]),
     ('Do Big Bang à vassoura', ['bb-bigbang','bb-gigante-vermelha','bb-supernova','bb-terra-jovem','bb-estromatolitos','bb-primeiras-plantas','bb-celulose','bb-madeira-corte','bb-pedra-lascada','bb-feixe-galhos','bb-vassoura-estrelas']),
     ('Fábrica, passo a passo', ['fab-injecao','fab-flocos-pet','fab-aparar','fab-torno','fab-montagem','fab-estoque']),
     ('Curiosidades', ['cal-calorimetro','cal-cupins','cal-vaca','cal-prato','rec-vassoura-gigante','rec-bruxas','rec-varricao','patente-desenho','muralha-vassoura','muralha-varrendo','mapa-globo','futuro-vassoura']),
     ('Causas, rivais e telas', ['causa-praia','causa-estadio','causa-gramado','causa-rua-india','conc-ringue','conc-mop','conc-aspirador','conc-robo','conc-rodo','conc-soprador','pc-silencio','pc-cerdas-gastas','liv-estante','hq-bruxa','des-vassoura-danca','voo-ceu','quadribol','pop-gondola'])]
    _seen = set()
    groups = [(t, [k for k in ks if not (k in _seen or _seen.add(k))]) for t, ks in groups]
    main = phead(cr, 'Galeria de vassouras', 'Imagens e vídeos de vassouras: os tipos, o uso, as vassouras de cada país, as cerdas vistas de perto, o laboratório e o caminho da fibra até a vassoura pronta.', None)
    main += '<section class="section"><div class="wrap"><h2 class="h2">Vídeos</h2><div class="gallery gallery--video">' + ''.join(video(k) for k in VIDS) + '</div>'
    for t, ks in groups:
        main += f'<h2 class="h2 h2--gal">{t}</h2><div class="gallery">' + ''.join(figure(k, sizes='(min-width: 900px) 330px, 50vw') for k in ks if k in IMG) + '</div>'
    main += _novas()
    main += '</div></section>'
    add('/galeria', 'Galeria de vassouras: imagens e vídeos de todos os tipos | vassoura.com.br', 'Imagens e vídeos de vassouras: piaçava, pelo, nylon, palha, vassourão, emborrachada, vassouras do mundo, vassouras em uso, detalhes das cerdas e a fabricação.', main, 'Galeria de vassouras', cr, kind='collection', img='lineup', published=TODAY, video_ld=list(VIDS))
