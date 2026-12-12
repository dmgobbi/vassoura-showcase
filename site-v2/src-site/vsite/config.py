"""Site-wide constants."""
import html, os
# Inputs live under DATA (the box: /workspace; CI: site-v2/inputs plus media-lock.json). See README.md.
DATA = os.environ.get('VASSOURA_DATA', '/workspace')
CI = os.environ.get('VASSOURA_CI') == '1'   # no raw media: media registries come from media-lock.json
ORIG = f'{DATA}/vassoura-artifact-clean'
OUT = os.environ.get('VASSOURA_OUT', '/workspace/vassoura-site-v2/public')
MEDIA = f'{DATA}/vassoura-media'; RESEARCH = f'{DATA}/vassoura-research'; AUDIO_SRC = f'{DATA}/vassoura-audio'
SITE = 'https://vassoura.com.br'
TODAY = '2026-11-29'; TODAY_BR = '29 de novembro de 2026'; R3D = '2026-11-28'
ORG = 'vassoura.com.br'
TAG = 'A referência brasileira em vassouras: guias, catálogo de vassouras, método de teste aberto, cultura e as vassouras do mundo, em português.'
esc = lambda s: html.escape(s, quote=True)

import os
SRC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATIC = os.path.join(SRC, 'static')  # copied verbatim into OUT (JS, data files)
NAV = [('Guias', '/guias'), ('Catálogo', '/catalogo'), ('Mundo', '/vassouras-do-mundo'), ('Perguntas', '/perguntas'), ('Loja', '/loja')]
NAV_MORE = [('Jogos', '/jogos'), ('Mapa', '/mapa-das-vassouras'), ('História', '/historia-da-vassoura'), ('Cultura', '/vassoura-na-cultura'), ('Catálogo cultural', '/cultura'), ('Vídeos', '/videos'), ('Redes', '/redes'), ('Ciência', '/do-big-bang-a-vassoura'), ('Laboratório', '/laboratorio')]
