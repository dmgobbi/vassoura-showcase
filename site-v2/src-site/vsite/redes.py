"""Redes sociais da marca: só as contas que existem (content/redes.json, escrito por tools/sync_redes.py).

Usado pelo rodapé de toda página, pelo bloco "Siga" da home, pelo /redes, por rel="me" e por sameAs."""
import json, os
from vsite.config import SRC, esc

_DATA = json.load(open(os.path.join(SRC, 'content', 'redes.json'), encoding='utf-8'))
CONTAS = _DATA['contas']
POSTS = _DATA['posts']
URLS = [c['url'] for c in CONTAS]

_ICONS = {
    'instagram': '<rect x="3.5" y="3.5" width="17" height="17" rx="5" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="17.2" cy="6.8" r="1.1" fill="currentColor"/>',
}
def icon(rede, size=20):
    d = _ICONS.get(rede, '<circle cx="12" cy="12" r="8" fill="none" stroke="currentColor" stroke-width="1.8"/>')
    return f'<svg class="soc__ico" viewBox="0 0 24 24" width="{size}" height="{size}" aria-hidden="true" focusable="false">{d}</svg>'

def foot_links():
    """Linha de ícones do rodapé: '<nav>' com um link por conta (vazio se não houver conta)."""
    if not CONTAS: return ''
    a = ''.join(f'<a href="{esc(c["url"])}" rel="me noopener" aria-label="{esc(c["nome"])}: @{esc(c["handle"])}">{icon(c["rede"], 18)}<span>{esc(c["nome"])}</span></a>' for c in CONTAS)
    return f'<nav aria-label="Redes sociais" class="foot__social"><a href="/redes">Siga</a>{a}</nav>'

def head_links():
    return ''.join(f'<link rel="me" href="{esc(u)}">' for u in URLS)

def home_block():
    """Bloco "Siga a vassoura" da home: um cartão por conta e o link para o /redes."""
    if not CONTAS: return ''
    cards = ''.join(f'<li><a class="soc__card" href="{esc(c["url"])}" rel="me noopener">{icon(c["rede"], 28)}<span class="soc__nome">{esc(c["nome"])}</span><span class="soc__handle">@{esc(c["handle"])}</span></a></li>' for c in CONTAS)
    more = 'Ver as últimas publicações' if len(CONTAS) <= 1 else 'Todas as redes e as últimas publicações'
    return ('<section class="section section--rule" aria-labelledby="h-siga"><div class="wrap"><div class="section__head"><h2 id="h-siga" class="h2">Siga a vassoura</h2>'
            '<p class="section__note">Vassouras com olhos, opinião e muito serviço, três vezes por dia.</p></div>'
            f'<ul class="soc__list">{cards}</ul><p><a class="more" href="/redes">{more}</a></p></div></section>')
