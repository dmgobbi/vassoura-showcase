"""Dependency-free charts: HTML bars, SVG line, SVG bubble map, SVG scale and SVG timeline.

Every chart is a <figure class="chart"> with a visible source line and the numbers in a table
(inside <details>) so screen readers and Markdown/LLM readers get the data too.
"""
import html
esc = lambda s: html.escape(str(s), quote=True)

def br(n, d=0):
    s = f'{n:,.{d}f}'
    return s.replace(',', 'X').replace('.', ',').replace('X', '.')

def _table(head, rows):
    """First column is the row heading; later cells get data-label so the table can stack as cards on a phone."""
    thead = '<thead><tr>' + ''.join(f'<th scope="col">{esc(h)}</th>' for h in head) + '</tr></thead>'
    body = []
    for r in rows:
        cells = []
        for i, c in enumerate(r):
            if i == 0:
                cells.append(f'<th scope="row">{c}</th>')
            else:
                label = esc(head[i]) if i < len(head) else ''
                cells.append(f'<td data-label="{label}">{c}</td>')
        body.append('<tr>' + ''.join(cells) + '</tr>')
    return ('<details class="chart__data"><summary>Ver os números</summary><div class="table-wrap"><table>'
            + thead + '<tbody>' + ''.join(body) + '</tbody></table></div></details>')

def _fig(title, inner, source, head, rows, cls=''):
    return (f'<figure class="chart{(" " + cls) if cls else ""}"><p class="chart__t">{esc(title)}</p>{inner}'
            f'<figcaption class="chart__src">Fonte: {source}</figcaption>{_table(head, rows)}</figure>')

def bars(title, rows, source, unit='', fmt=lambda v: br(v), hl=(), head=('Item', 'Valor')):
    """rows: [(label, value)] -> horizontal bars, longest = 100%."""
    mx = max(v for _, v in rows) or 1
    li = ''.join(f'<li class="chart__row{" is-hl" if k in hl else ""}"><span class="chart__k">{esc(k)}</span><span class="chart__track"><span class="chart__bar" style="width:{max(0.6, 100 * v / mx):.1f}%"></span></span>'
                 f'<span class="chart__v">{fmt(v)}{unit}</span></li>' for k, v in rows)
    return _fig(title, f'<ul class="chart__bars" role="list">{li}</ul>', source, head, [(esc(k), fmt(v) + unit) for k, v in rows])

def line(title, pts, source, unit='', ylabel='', fmt=lambda v: br(v), notes=(), head=('Ano', 'Valor')):
    """pts: [(year, value)] -> SVG line with area, first/last labels and optional notes [(year, text)]."""
    W, H, L, R, T, B = 640, 280, 56, 16, 18, 34
    xs = [x for x, _ in pts]; ys = [y for _, y in pts]
    x0, x1 = min(xs), max(xs)
    mag = 10 ** max(0, len(str(int(max(ys) / 4))) - 1); step = next(m * mag for m in (1, 2, 2.5, 5, 10) if m * mag * 4 >= max(ys)); y1 = step * 4
    X = lambda x: L + (x - x0) / (x1 - x0) * (W - L - R)
    Y = lambda y: T + (1 - y / y1) * (H - T - B)
    d = ' '.join(f'{"M" if i == 0 else "L"}{X(x):.1f},{Y(y):.1f}' for i, (x, y) in enumerate(pts))
    area = d + f' L{X(x1):.1f},{Y(0):.1f} L{X(x0):.1f},{Y(0):.1f} Z'
    grid = ''
    for g in range(0, 5):
        v = step * g; grid += f'<line x1="{L}" x2="{W - R}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" class="chart__grid"/><text x="{L - 6}" y="{Y(v) + 4:.1f}" text-anchor="end" class="chart__ax">{fmt(v)}</text>'
    ticks = ''.join(f'<text x="{X(x):.1f}" y="{H - 12}" text-anchor="middle" class="chart__ax">{x}</text>' for x in xs if (x - x0) % 5 == 0 or x == x1)
    dots = ''.join(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="3.2" class="chart__dot" data-t="{x}: {fmt(y)}{unit}"><title>{x}: {fmt(y)}{unit}</title></circle>' for x, y in pts)
    lab = (f'<text x="{X(xs[0]) + 6:.1f}" y="{Y(ys[0]) - 8:.1f}" class="chart__lab">{fmt(ys[0])}{unit}</text>'
           f'<text x="{X(xs[-1]) - 4:.1f}" y="{Y(ys[-1]) - 16:.1f}" text-anchor="end" class="chart__lab">{fmt(ys[-1])}{unit}</text>')
    nts = ''.join(f'<line x1="{X(x):.1f}" x2="{X(x):.1f}" y1="{T}" y2="{H - B}" class="chart__note"/><text x="{X(x) + 4:.1f}" y="{T + 12 + 14 * i}" class="chart__ax">{esc(t)}</text>' for i, (x, t) in enumerate(notes))
    svg = (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(title)}: de {fmt(ys[0])}{unit} em {xs[0]} a {fmt(ys[-1])}{unit} em {xs[-1]}." class="chart__svg chart__svg--line">'
           f'{grid}{nts}<line class="chart__guide" x1="0" x2="0" y1="{T}" y2="{H - B}"/><path d="{area}" class="chart__area"/><path d="{d}" class="chart__line"/>{dots}{lab}{ticks}'
           + (f'<text x="{L}" y="{T - 5}" class="chart__ax">{esc(ylabel)}</text>' if ylabel else '') + '</svg>')
    return _fig(title, f'<div class="chart__plot">{svg}</div>', source, head, [(x, fmt(y) + unit) for x, y in pts])

def bubble_map(title, pts, source, unit='', fmt=lambda v: br(v), head=('País', 'Valor')):
    """pts: [(name, lon, lat, value)] -> world map (same projection as /mapa-das-vassouras) with circles ∝ √value."""
    from vsite import widgets as w
    mx = max(p[3] for p in pts)
    land = ''.join(f'<path class="land" d="{w._intpath(dd)}"/>' for iso, dd in w._paths)
    circ = ''
    for n, lon, lat, v in sorted(pts, key=lambda p: -p[3]):
        cx, cy = w._proj(lon, lat); r = 4 + 34 * (v / mx) ** 0.5
        circ += f'<circle cx="{cx}" cy="{cy}" r="{r:.1f}" class="chart__bub" tabindex="0" data-t="{esc(n)}: {fmt(v)}{unit}"><title>{esc(n)}: {fmt(v)}{unit}</title></circle>'
    lbl = ''.join(f'<text x="{w._proj(lon, lat)[0]}" y="{w._proj(lon, lat)[1] + 4}" text-anchor="middle" class="chart__bubt">{esc(n)}</text>' for n, lon, lat, v in pts[:5])
    svg = f'<svg viewBox="0 0 1000 403" role="img" aria-label="{esc(title)}" class="chart__svg chart__map">{land}{circ}{lbl}</svg>'
    return _fig(title, f'<div class="chart__plot">{svg}</div>', source, head, [(esc(n), fmt(v) + unit) for n, _, _, v in pts], cls='chart--map')

def scale(title, items, source, head=('O quê', 'Altura')):
    """items: [(label, meters)] -> side-by-side bars to scale (the comic 'how big is it')."""
    W, H, B = 640, 300, 30; mx = max(m for _, m in items); n = len(items); bw = min(90, (W - 40) / n - 24)
    out = ''
    for i, (k, m) in enumerate(items):
        x = 30 + i * ((W - 40) / n); h = max(2, (H - B - 40) * m / mx)
        out += (f'<rect x="{x:.1f}" y="{H - B - h:.1f}" width="{bw:.1f}" height="{h:.1f}" class="chart__col{" is-hl" if i == n - 1 else ""}"><title>{esc(k)}: {br(m, 2)} m</title></rect>'
                f'<text x="{x + bw / 2:.1f}" y="{H - B - h - 6:.1f}" text-anchor="middle" class="chart__lab">{br(m, 2)} m</text>'
                f'<text x="{x + bw / 2:.1f}" y="{H - 10}" text-anchor="middle" class="chart__ax">{esc(k)}</text>')
    svg = f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(title)}" class="chart__svg"><line x1="10" x2="{W - 10}" y1="{H - B}" y2="{H - B}" class="chart__base"/>{out}</svg>'
    return _fig(title, svg, source, head, [(esc(k), br(m, 2) + ' m') for k, m in items])

def timeline(title, events, source, head=('Ano', 'O que aconteceu')):
    """events: [(year:int, short label)] -> evenly spaced dotted timeline (order, not scale), labels alternate above/below."""
    n = len(events); W, H = 900, 200; mid = H / 2
    X = lambda i: 62 + i * (W - 124) / (n - 1)
    out = f'<line x1="20" x2="{W - 20}" y1="{mid}" y2="{mid}" class="chart__base"/>'
    for i, (y, t) in enumerate(events):
        up = i % 2 == 0; ty = mid - 44 if up else mid + 34
        out += (f'<circle cx="{X(i):.1f}" cy="{mid}" r="5" class="chart__dot"><title>{y}: {esc(t)}</title></circle>'
                f'<line x1="{X(i):.1f}" x2="{X(i):.1f}" y1="{mid}" y2="{mid - 20 if up else mid + 20}" class="chart__note"/>'
                f'<text x="{X(i):.1f}" y="{ty}" text-anchor="middle" class="chart__ax"><tspan class="chart__yr" x="{X(i):.1f}">{y}</tspan><tspan x="{X(i):.1f}" dy="14">{esc(t)}</tspan></text>')
    svg = f'<div class="chart__scroll"><svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(title)}" class="chart__svg chart__tl">{out}</svg></div>'
    return _fig(title, svg, source, head, [(y, esc(t)) for y, t in events])
