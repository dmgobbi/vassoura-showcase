"""The page model: every page is one dict appended to PAGES via add()."""
from vsite.config import TODAY
PAGES = []
def add(path, title, desc, main, h1, crumbs, kind='page', img='lineup', faq=None, date=TODAY, published='2026-11-24', extra_ld=None, scripts='', md=True, video_ld=None):
    PAGES.append(dict(path=path, title=title, desc=desc, main=main, h1=h1, crumbs=crumbs, kind=kind, img=img, faq=faq or [], date=date, published=published, extra_ld=extra_ld or [], scripts=scripts, md=md, video_ld=video_ld or []))


def article(path, p, crumbs, meta, *, kind='article', published=TODAY, toc=True, toc_title='Nesta página', single_doc_if_no_toc=True,
            side='', field=False, after='', scripts='', body_hook=None, widgets=None, extra_video_ld=(), dedupe_video_ld=True, head=None):
    """The data-driven page: one content dict `p` -> one registered page.

    `p` needs: html (with {{fig:key|caption}} / {{vid:key|caption}} tokens), h1, lead, title, desc, img, faq [(q, a)], fontes [(name, url)].
    `widgets` maps {{NAME}} placeholders in p['html'] to ready HTML (charts, maps, players).
    """
    from vsite.components import qa_html, fontes_html, phead, toc_html, vids_of
    from vsite.media import fill_figs, IMG
    h = p['html']
    for name, w in (widgets or {}).items(): h = h.replace('{{' + name + '}}', w)
    body = fill_figs(h)
    if body_hook: body = body_hook(body)
    art = body + qa_html(p['faq']) + fontes_html(p['fontes'])
    main = head if head else phead(crumbs, p['h1'], p['lead'], meta, field=field, side=side)   # head: a page's own opening (e.g. /zoom)
    t = toc_html(art, toc_title) if toc else ''
    doc = 'doc' if (t or not single_doc_if_no_toc) else 'doc doc--single'
    main += f'<div class="{doc}">' + t + f'<article class="prose">{art}</article></div>' + after
    add(path, p['title'] + ' | vassoura.com.br', p['desc'], main, p['h1'], crumbs, kind=kind, img=p['img'] if p['img'] in IMG else 'lineup',
        faq=p['faq'], published=published, scripts=scripts, video_ld=vids_of(h, dedupe_video_ld) + list(extra_video_ld))
