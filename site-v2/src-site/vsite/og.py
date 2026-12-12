"""The OG card: one 1200x630 JPEG per page (title + photo), cached by content hash.

Interface: og_image(slug, title, img_key, label) -> '/og/<slug>.jpg'. Hides fonts, wrapping, the CI reuse rule
(unchanged hash -> reuse the uploaded image) and where the photo comes from (raw file on the box, live site in CI).
"""
import os, json, hashlib
from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont
from vsite.config import CI, MEDIA, ORIG, OUT, SITE
from vsite import mediaproc as media, lock
from vsite.media import IMG

# fonts (variable Unbounded + Atkinson, converted once from the site woff2)
ttf = f'{MEDIA}/unbounded.ttf'
if not os.path.exists(ttf):
    t = TTFont(f'{ORIG}/assets/unbounded-latin-wght-normal.D5afBTBx.woff2'); t.flavor = None; t.save(ttf)
    t2 = TTFont(f'{ORIG}/assets/atkinson-hyperlegible-next-latin-wght-normal.BcXVPD7q.woff2'); t2.flavor = None; t2.save(f'{MEDIA}/atkinson.ttf')
def font(sz, w, f=ttf):
    ft = ImageFont.truetype(f, sz)
    try: ft.set_variation_by_axes([w])
    except Exception: pass
    return ft
def wrap(d, text, ft, maxw):
    words = text.split(); lines = []; cur = ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=ft) <= maxw: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines
os.makedirs(f'{OUT}/og', exist_ok=True)
def _og_home(im, d, src, W, H):
    """Home card: the hero photo (piaçava broom leaning on the wall) full bleed, headline on its dark left side."""
    sc = max(W / src.width, H / src.height); r = src.resize((int(src.width * sc) + 1, int(src.height * sc) + 1), Image.LANCZOS)
    x0 = (r.width - W) // 2; y0 = (r.height - H) // 2; im.paste(r.crop((x0, y0, x0 + W, y0 + H)), (0, 0))
    g = Image.new('L', (W, 1))   # left-to-right veil so the type reads on any part of the photo
    for x in range(W): g.putpixel((x, 0), int(235 * max(0.0, 1 - x / (W * 0.72)) ** 1.1))
    im.paste(Image.new('RGB', (W, H), '#0a0907'), (0, 0), g.resize((W, H)))
    d = ImageDraw.Draw(im); wf = font(36, 760)
    d.text((64, 56), 'vassoura', font=wf, fill='#ffffff'); wl = d.textlength('vassoura', font=wf)
    d.text((64 + wl, 56), '.com.br', font=font(36, 420), fill='#ffffff')
    d.rectangle([64, 150, 64 + 72, 156], fill='#f2c12e')
    y = 190
    for ln in ('A referência', 'brasileira em', 'vassouras.'):
        d.text((64, y), ln, font=font(76, 760), fill='#ffffff'); y += 92
    d.text((64, H - 84), 'Guias, catálogo e método de teste aberto', font=font(28, 500, f'{MEDIA}/atkinson.ttf'), fill='#e9e4d8')
def og_image(slug, title, k, label):
    out = f'{OUT}/og/{slug}.jpg'
    home = slug == 'home'   # the home card is the full-bleed hero photo (v2); every other page keeps the v1 card and hash
    ih = hashlib.sha256(json.dumps([slug, title, k, label, 2 if home else 1]).encode()).hexdigest()[:16]; lock.OG[slug] = ih
    # unchanged hash AND the file is really in the published set: reuse it (a hash with no file made /og/home.jpg a 404)
    if CI and lock.get('og').get(slug) == ih and f'/og/{slug}.jpg' in lock.get('files'): return f'/og/{slug}.jpg'
    if home:
        k = 'hero-cine'
    W, H = 1200, 630; im = Image.new('RGB', (W, H), '#f2c12e'); d = ImageDraw.Draw(im)
    _rp = media.raw_path(k)
    if _rp: src = Image.open(_rp).convert('RGB')
    else:   # CI: largest processed width of the photo, from the live site (content-addressed media never changes in place)
        import urllib.request, io
        src = Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(f'{SITE}/img/{k}-{IMG[k]["widths"][-1]}.webp', headers={'User-Agent': 'vassoura-build/1 (+https://vassoura.com.br)'}), timeout=60).read())).convert('RGB')
    if home: _og_home(im, d, src, W, H); im.save(out, 'JPEG', quality=86, optimize=True, progressive=True); return f'/og/{slug}.jpg'
    pw = 560; sw, sh = src.size; sc = max(pw / sw, H / sh); r = src.resize((int(sw * sc) + 1, int(sh * sc) + 1), Image.LANCZOS)
    x0 = (r.width - pw) // 2; y0 = (r.height - H) // 2; im.paste(r.crop((x0, y0, x0 + pw, y0 + H)), (W - pw, 0))
    d.rectangle([W - pw - 6, 0, W - pw, H], fill='#121212')
    d.text((56, 52), 'vassoura', font=font(34, 760), fill='#121212'); wl = d.textlength('vassoura', font=font(34, 760))
    d.text((56 + wl, 52), '.com.br', font=font(34, 420), fill='#121212')
    d.text((56, 112), label.upper(), font=font(20, 600, f'{MEDIA}/atkinson.ttf'), fill='#121212')
    for sz in (64, 56, 50, 44, 38):
        ft = font(sz, 700); lines = wrap(d, title, ft, W - pw - 110)
        if len(lines) * sz * 1.08 <= 330: break
    y = 170
    for ln in lines: d.text((56, y), ln, font=ft, fill='#121212'); y += int(sz * 1.1)
    d.rectangle([56, H - 92, 56 + 64, H - 86], fill='#121212')
    d.text((56, H - 72), 'A referência brasileira em vassouras', font=font(24, 600, f'{MEDIA}/atkinson.ttf'), fill='#121212')
    im.save(out, 'JPEG', quality=84, optimize=True, progressive=True)
    return f'/og/{slug}.jpg'

