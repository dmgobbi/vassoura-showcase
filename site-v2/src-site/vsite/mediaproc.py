from vsite.config import MEDIA, CI
from vsite import lock
import os
import json
import subprocess
from PIL import Image
RAW=f'{MEDIA}/raw'; VID=f'{MEDIA}/vid'
RAWS=[RAW,f'{MEDIA}/r3/raw',f'{MEDIA}/r4/raw',f'{MEDIA}/r5/raw',f'{MEDIA}/r6/raw']; VIDS_D=[VID,f'{MEDIA}/r3/vid',f'{MEDIA}/r4/vid',f'{MEDIA}/r5/vid',f'{MEDIA}/r6/vid']
RENAME={f'{MEDIA}/r3/raw/feira-vassouras':'feira-livre',f'{MEDIA}/r3/vid/feira-vassouras':'feira-livre'}
def raw_path(k):
    if CI: return None
    for d in RAWS:
        if not os.path.isdir(d): continue
        for f in sorted(os.listdir(d)):
            if f.endswith('.webp') and RENAME.get(f'{d}/{f[:-5]}',f[:-5])==k: return f'{d}/{f}'
def _ls(dirs,ext):
    for d in dirs:
        if not os.path.isdir(d): continue
        for f in sorted(os.listdir(d)):
            if f.endswith(ext):
                b=f[:-len(ext)]; yield RENAME.get(f'{d}/{b}',b), f'{d}/{f}'
def process_images(out):
    if CI: return lock.get('img')
    os.makedirs(f'{out}/img',exist_ok=True); meta={}
    cache=f'{out}/img/_meta.json'
    old=json.load(open(cache)) if os.path.exists(cache) else {}
    for k,src in _ls(RAWS,'.webp'):
        if k in BAD: continue
        st=os.stat(src).st_mtime
        if k in old and old[k].get('mt')==st and all(os.path.exists(f'{out}/img/{k}-{w}.webp') for w in old[k]['widths']):
            meta[k]=old[k]; continue
        im=Image.open(src).convert('RGB'); W,H=im.size
        widths=sorted(set([w for w in (480,960,1600) if w<W]+[min(W,1600)]))
        for w in widths:
            h=round(H*w/W); r=im.resize((w,h),Image.LANCZOS)
            r.save(f'{out}/img/{k}-{w}.webp','WEBP',quality=76,method=6)
            r.save(f'{out}/img/{k}-{w}.avif','AVIF',quality=55,speed=6)
        meta[k]=dict(w=W,h=H,widths=widths,mt=st)
    json.dump(meta,open(cache,'w'))
    return meta
BAD={'macro-piacava-pontas','cat-curling'}
BADV=set()
def process_videos(out):
    if CI: return lock.get('vid')
    os.makedirs(f'{out}/vid',exist_ok=True); meta={}
    for k,src in _ls(VIDS_D,'.mp4'):
        if k in BADV: continue
        mp4=f'{out}/vid/{k}.mp4'; webm=f'{out}/vid/{k}.webm'; poster=f'{out}/vid/{k}.webp'
        if not os.path.exists(mp4):
            subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-an','-vf','scale=1280:-2,fps=24','-c:v','libx264','-profile:v','high','-preset','slow','-crf','27','-pix_fmt','yuv420p','-movflags','+faststart',mp4],check=True)
        if not os.path.exists(webm):
            subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-an','-vf','scale=1280:-2,fps=24','-c:v','libvpx-vp9','-b:v','0','-crf','38','-row-mt','1','-deadline','good','-cpu-used','2',webm],check=True)
        if not os.path.exists(poster):
            subprocess.run(['ffmpeg','-v','error','-y','-i',mp4,'-frames:v','1','-q:v','80',poster],check=True)
        w,h=map(int,subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0',mp4],capture_output=True,text=True).stdout.strip().split(','))
        meta[k]=dict(w=w,h=h,mp4=os.path.getsize(mp4),webm=os.path.getsize(webm))
    return meta

def has_video(k):
    """A processed video exists for k (raw mp4 on the box, media-lock.json in CI)."""
    return k in lock.get('vid') if CI else any(b == k for b, _ in _ls(VIDS_D, '.mp4'))
