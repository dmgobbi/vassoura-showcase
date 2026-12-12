"""Original pages from the first artifact, patched and re-skinned."""
import re
import json
from vsite.config import ORIG, TODAY, TODAY_BR
from vsite.media import IMG, VIDS, figure, video
from vsite.components import OLD_FIGS, OLD_GUIDES, PAGE_IMG, extract_faq, fix_links, guide_cards_html, insert_after_h2, related_for, strip_old_more
from vsite.legacy_patches import GLOBAL_PATCH, PATCH
from vsite.model import add, PAGES
def build():
    pages_json = {p['file']: p for p in json.load(open(f'{ORIG}/_pages.json'))}
    def orig_main(f):
        s = open(f'{ORIG}/{f}', encoding='utf-8').read()
        i = s.find('<main id="conteudo">') + len('<main id="conteudo">'); j = s.find('</main>')
        return s[i:j]

    for f in ['guias/' + x + '.html' for x in OLD_GUIDES] + ['anatomia-da-vassoura.html','como-a-vassoura-e-feita.html','glossario.html','perguntas.html','para-marcas.html']:
        meta = pages_json[f]; h = orig_main(f)
        h = fix_links(h)
        for a, b in GLOBAL_PATCH: h = re.sub(a, b, h, flags=re.S)   # site-wide: most pages don't carry the old line
        for a, b in PATCH.get(f, []):   # page patches must hit; a miss means the patch is dead and should go
            h2 = re.sub(a, b, h, flags=re.S)
            if h2 == h: print('  !! patch miss', f, a[:50])
            h = h2
        h = strip_old_more(h)
        h = re.sub(r'atualizado em <time datetime="[^"]+">[^<]+</time>', f'atualizado em <time datetime="{TODAY}">{TODAY_BR}</time>', h)
        for hid, k, cap in OLD_FIGS.get(f, []):
            if cap == 'vid' and k in VIDS: block = video(k)
            elif k in IMG: block = figure(k, cap if cap and cap != 'vid' else None)
            else: continue
            h = insert_after_h2(h, hid, block)
        slug = f[:-5]
        path = '/' + slug
        if f.startswith('guias/'):
            s = slug.split('/')[1]
            h += guide_cards_html(related_for(s))
            cr = [('Início', '/'), ('Guias', '/guias'), (meta['h1'], path)]
            add(path, meta['title'], meta['description'], h, meta['h1'], cr, kind='guide', img=OLD_GUIDES[s][2], faq=extract_faq(h))
        else:
            cr = [('Início', '/'), (meta['h1'], path)]
            kind = 'article' if slug in ('anatomia-da-vassoura', 'como-a-vassoura-e-feita', 'vassouras-do-mundo', 'glossario') else 'page'
            if slug == 'perguntas': kind = 'faq'
            add(path, meta['title'], meta['description'], h, meta['h1'], cr, kind=kind, img=PAGE_IMG.get(slug, 'lineup'), faq=extract_faq(h))
