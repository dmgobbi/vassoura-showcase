"""Information architecture: every page belongs to one hub, and the breadcrumb follows it.

The header hubs are Guias, Catálogo, Mundo, Jogos, Perguntas and, under "Mais", História, Cultura, Ciência and
Laboratório. /sobre gathers the institutional pages (footer). A page under a path prefix (/guias/, /catalogo/,
/mundo/, /jogos/, /listas/) belongs to that prefix's hub; every other page is listed below. The build fails when a
page has no hub (vsite/sections/ia.py), and each hub page gets cards for any page of its own that it does not link yet.

HUBS: hub path -> (crumb label, parent hub or None, prefix or None, extra pages)
"""
HUBS = {
    '/guias': ('Guias', None, '/guias/', [
        '/anatomia-da-vassoura', '/como-a-vassoura-e-feita', '/vassoura-passo-a-passo', '/glossario',
        '/pros-e-contras-da-vassoura', '/concorrentes-da-vassoura']),
    '/catalogo': ('Catálogo', None, '/catalogo/', ['/vassouras-mais-populares', '/galeria', '/vassouras-online']),
    '/vassouras-do-mundo': ('Mundo', None, '/mundo/', [
        '/vassouras-de-verdade', '/brasil-e-o-mundo', '/mapa-das-vassouras', '/vassoura-em-outros-idiomas', '/quem-varre-a-grande-muralha',
        '/quantas-vassouras-existem']),
    '/jogos': ('Jogos', None, '/jogos/', []),
    '/perguntas': ('Perguntas', None, None, ['/o-que-o-brasil-pesquisa', '/o-que-o-mundo-pergunta']),
    '/historia-da-vassoura': ('História', None, None, ['/patentes-de-vassoura', '/recordes-de-vassoura', '/futuro-da-vassoura']),
    '/vassoura-na-cultura': ('Cultura', None, None, [
        '/vassouras-no-cinema', '/vassouras-nos-livros', '/vassouras-nos-quadrinhos', '/vassouras-nos-desenhos-animados',
        '/vassouras-voadoras', '/supersticoes-com-vassoura', '/famosos-e-vassouras', '/quem-varre', '/musicas-sobre-vassouras',
        '/voz-da-vassoura', '/videos', '/vassoura-e-boas-causas', '/listas', '/cultura']),
    '/listas': ('Listas', '/vassoura-na-cultura', '/listas/', []),
    '/cultura': ('Catálogo cultural', '/vassoura-na-cultura', '/cultura/', []),
    '/do-big-bang-a-vassoura': ('Ciência', None, None, ['/zoom', '/quantas-calorias-tem-uma-vassoura']),
    '/laboratorio': ('Laboratório', None, None, ['/dados', '/mercado-de-vassouras']),
    '/loja': ('Loja', None, '/loja/', []),
    '/sobre': ('Sobre', None, None, ['/privacidade', '/para-marcas', '/redes']),
}

# permanent moves (301): old path -> new path. The Worker serves these (deploy/worker.tpl.js); the .md twin moves too.
REDIRECTS = {
    '/jogos/zoom-da-vassoura': '/zoom',
    '/mais-vendidas': '/vassouras-mais-populares',     # same question (what sells in Brazil); merged on 29/11/2026
}

# heading of the cards a hub page gets for pages it does not link yet
INDEX_TITLE = 'Tudo em {label}'
