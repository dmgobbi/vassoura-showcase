"""Hub lookup for the information architecture in content/arquitetura.py (used by the IA pass and the header)."""
from content.arquitetura import HUBS


def hub_of(path):
    if path == '/' or path in HUBS and HUBS[path][1] is None: return None
    for h, (_, parent, prefix, extra) in HUBS.items():
        if path in extra or (prefix and path.startswith(prefix)): return h
    for h, (_, parent, _, _) in HUBS.items():
        if path == h: return parent
    raise SystemExit(f'ia: {path} has no hub; add it to content/arquitetura.py HUBS')


def trail(path, own):
    """Breadcrumb for `path` whose own crumb label is `own`."""
    chain = []; h = hub_of(path)
    while h:
        chain.insert(0, (HUBS[h][0], h)); h = hub_of(h)
    return [('Início', '/')] + chain + [(own, path)]


def ancestors(path):
    """Hub paths above `path`, nearest first."""
    out = []; h = hub_of(path) if path != '/' else None
    while h: out.append(h); h = hub_of(h)
    return out
