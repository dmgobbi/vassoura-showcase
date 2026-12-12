"""media-lock.json: what the build knows about binary media that is NOT in git.

On the box (raw media present) every build rewrites it: image/video/audio metadata, the OG input hashes, and the
content hash of every file under img/ vid/ audio/ og/. In CI (VASSOURA_CI=1) the build reads it instead of
processing raw media, and deploy.prepare() points the manifest at the already-uploaded KV values for those files.
"""
import os, json, hashlib
from vsite.config import SRC, OUT, CI
CI = CI
PATH = os.path.join(SRC, 'media-lock.json')
MEDIA_DIRS = ('img', 'vid', 'audio', 'og')
_lock = json.load(open(PATH)) if os.path.exists(PATH) else {}
if CI and not _lock: raise SystemExit('VASSOURA_CI=1 needs src-site/media-lock.json (run a build on the box first)')
OG = {}   # slug -> input hash, filled by render.og_image

def get(section): return _lock.get(section, {})

def sha40(fp): return hashlib.sha256(open(fp, 'rb').read()).hexdigest()[:40]

def write(img, vid, audio, reels=None):
    if CI: return
    files = {}
    for d in MEDIA_DIRS:
        for root, _, fs in os.walk(os.path.join(OUT, d)):
            for f in sorted(fs):
                fp = os.path.join(root, f); files['/' + os.path.relpath(fp, OUT)] = sha40(fp)
    og = dict(OG)
    import sys
    if '--deploy' not in sys.argv:
        # OG cards are made in CI. A plain box build must not record cards that never reached KV, or the CI
        # deploy refuses them ("in media-lock.json but not in KV"): keep only entries the lock already had.
        old_og, old_files = _lock.get('og', {}), _lock.get('files', {})
        og = {k: v for k, v in og.items() if old_og.get(k) == v}
        files = {k: v for k, v in files.items() if not k.startswith('/og/') or old_files.get(k) == v}
    data = {'img': {k: {x: v[x] for x in v if x != 'mt'} for k, v in img.items()}, 'vid': vid,
            'audio': audio, 'reels': reels if reels is not None else _lock.get('reels', {}), 'og': og, 'files': dict(sorted(files.items()))}
    json.dump(data, open(PATH, 'w'), ensure_ascii=False, indent=0)   # keep insertion order: the gallery follows it
