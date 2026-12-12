"""Reels (/videos): encode the vertical masters in MEDIA/reels/ into OUT/vid/reels/ (mp4 with sound + webp poster).

Each mp4 stays under 2.6 MB so it fits one KV value uploaded from the box (deploy.py refuses files over 2.9 MB).
In CI there are no masters: the metadata comes from media-lock.json ("reels").
"""
import os, subprocess
from PIL import Image
from vsite.config import OUT, MEDIA, CI, SITE
from vsite import lock
from content.reels import REELS

SRC_D = f'{MEDIA}/reels'
MAX_BYTES = int(2.6 * 1024 * 1024)
W, H = 720, 1280

def _dur(f):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)

def _encode(src, mp4, poster, t):
    if os.path.exists(mp4) and os.path.exists(poster) and min(os.path.getmtime(mp4), os.path.getmtime(poster)) >= os.path.getmtime(src): return
    os.makedirs(os.path.dirname(mp4), exist_ok=True)
    for crf, rate in ((28, 560), (31, 420)):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-map_metadata', '-1', '-vf', f'scale={W}:{H}:flags=lanczos',
                        '-c:v', 'libx264', '-preset', 'slow', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-crf', str(crf),
                        '-maxrate', f'{rate}k', '-bufsize', f'{rate * 2}k', '-c:a', 'aac', '-b:a', '80k', '-ac', '2',
                        '-movflags', '+faststart', mp4], check=True)
        if os.path.getsize(mp4) <= MAX_BYTES: break
    else:
        raise SystemExit(f'{mp4}: {os.path.getsize(mp4)} bytes, over {MAX_BYTES}')
    png = poster + '.png'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', src, '-frames:v', '1', '-vf', 'scale=540:960:flags=lanczos', png], check=True)
    Image.open(png).convert('RGB').save(poster, 'WEBP', quality=74, method=6); os.remove(png)

def process_reels(out=OUT):
    if CI: return lock.get('reels')
    meta = {}
    for r in REELS:
        src = f'{SRC_D}/{r["src"]}.mp4'
        if not os.path.exists(src): raise SystemExit(f'missing reel master {src}')
        mp4, poster = f'{out}/vid/reels/{r["slug"]}.mp4', f'{out}/vid/reels/{r["slug"]}.webp'
        _encode(src, mp4, poster, r['poster'])
        meta[r['slug']] = dict(mp4=mp4[len(out):], poster=poster[len(out):], w=W, h=H, dur=round(_dur(mp4), 2), kb=os.path.getsize(mp4) // 1024)
    return meta

REEL_META = process_reels()

def mmss(sec): sec = round(sec); return f'{sec // 60}:{sec % 60:02d}'

def reel_ld(r, page):
    m = REEL_META[r['slug']]
    return {'@type': 'VideoObject', 'name': r['titulo'], 'description': r['texto'], 'inLanguage': 'pt-BR',
            'thumbnailUrl': [SITE + m['poster']], 'contentUrl': SITE + m['mp4'], 'url': f'{SITE}{page}#{r["slug"]}',
            'uploadDate': '2026-11-29T12:00:00-03:00', 'duration': f'PT{int(m["dur"] // 60)}M{round(m["dur"] % 60)}S',
            'transcript': r['roteiro'], 'isFamilyFriendly': True, 'publisher': {'@id': SITE + '/#org'}}
