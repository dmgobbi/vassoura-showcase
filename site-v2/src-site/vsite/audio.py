"""Audio: compress masters into OUT/audio/ and render accessible players (with lyrics/transcript)."""
import os, re, subprocess, html
from vsite.config import OUT, CI
from vsite import lock
from content.audio import MUSICAS, VOZ
esc = lambda s: html.escape(s, quote=True)

def _encode(src, dst, voice):
    if os.path.exists(dst) and os.path.getmtime(dst) >= os.path.getmtime(src): return
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    args = ['-ac', '1', '-b:a', '48k'] if voice else ['-ac', '2', '-b:a', '96k']
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-map_metadata', '-1', '-c:a', 'libmp3lame', *args, dst], check=True)

def _dur(f):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)

def process_audio(out=OUT):
    if CI: return lock.get('audio')
    meta = {}
    for t in MUSICAS: d = f'{out}/audio/musicas/{t["slug"]}.mp3'; _encode(t['src'], d, False); meta[t['slug']] = dict(url=d[len(out):], dur=_dur(d), kb=os.path.getsize(d) // 1024)
    for t in VOZ: d = f'{out}/audio/voz/{t["slug"]}.mp3'; _encode(t['src'], d, True); meta[t['slug']] = dict(url=d[len(out):], dur=_dur(d), kb=os.path.getsize(d) // 1024)
    return meta

AUDIO = process_audio()

def lyrics(path):
    """Lyrics/script text without production notes: drop header lines before the first [tag] or blank line, and [stage directions]."""
    s = open(path, encoding='utf-8').read()
    lines = s.splitlines()
    i = next((n for n, l in enumerate(lines) if l.startswith('[')), None)
    if i is None:  # monologue: 3 header lines then blank
        i = next((n for n, l in enumerate(lines) if not l.strip()), 0) + 1
    body = '\n'.join(lines[i:])
    body = re.sub(r'^\[[^\]]*\]\s*$', '', body, flags=re.M)      # section tags on their own line
    body = re.sub(r'\[[^\]]*\]\s*', '', body)                      # inline stage directions
    paras = [p.strip() for p in re.split(r'\n\s*\n', body) if p.strip()]
    return ''.join('<p>' + '<br>'.join(esc(l) for l in p.splitlines()) + '</p>' for p in paras)

def mmss(sec): sec = round(sec); return f'{sec // 60}:{sec % 60:02d}'

def player(t, label='Letra', open_text=False, heading='h3'):
    m = AUDIO[t['slug']]
    return (f'<figure class="audio" id="faixa-{t["slug"]}"><figcaption><b>{esc(t["nome"])}</b>'
            + (f' · {esc(t["estilo"])}' if t.get('estilo') else '') + f' · {mmss(m["dur"])}</figcaption>'
            f'<audio controls preload="none" src="{m["url"]}">Seu navegador não toca áudio. <a href="{m["url"]}">Baixe o MP3</a>.</audio>'
            f'<details{" open" if open_text else ""}><summary>{label}</summary>{lyrics(t["letra"])}</details></figure>')

def audio_ld(t, kind='MusicRecording'):
    from vsite.config import SITE
    m = AUDIO[t['slug']]
    d = {'@type': kind, 'name': t['nome'], 'inLanguage': 'pt-BR', 'duration': f'PT{int(m["dur"] // 60)}M{round(m["dur"] % 60)}S',
         'url': SITE + '/musicas-sobre-vassouras#faixa-' + t['slug'] if kind == 'MusicRecording' else SITE + '/voz-da-vassoura#faixa-' + t['slug'],
         'publisher': {'@id': SITE + '/#org'}}
    if kind == 'MusicRecording': d['audio'] = {'@type': 'AudioObject', 'contentUrl': SITE + m['url'], 'encodingFormat': 'audio/mpeg'}
    else: d['contentUrl'] = SITE + m['url']; d['encodingFormat'] = 'audio/mpeg'
    return d
