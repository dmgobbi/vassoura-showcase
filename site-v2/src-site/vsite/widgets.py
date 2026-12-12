"""Interactive widgets shared by data pages: reveal/scroll JS, language list, world map."""
from vsite.config import RESEARCH
import json
from vsite.config import esc
from vsite.content import WORLD
import unicodedata as _ud
R4_JS = '''<script>(function(){var d=document,h=d.documentElement;var rm=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
if(!rm&&'IntersectionObserver' in window){h.classList.add('js');
var rv=d.querySelectorAll('.prose>h2,.prose>p,.prose>figure,.prose>ul,.prose>ol,.prose>.table-wrap,.prose>.proscons,.prose>.alert');
rv.forEach(function(e,i){if(i>1)e.classList.add('reveal')});
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('is-in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px'});
d.querySelectorAll('.reveal,.story-step').forEach(function(e){io.observe(e)});
var clk=d.querySelector('[data-clock]');var b=d.querySelector('[data-build]');var bl=d.querySelector('[data-build-label]');
var io2=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;var t=e.target;
if(t.classList.contains('story-step')&&clk){clk.textContent=t.getAttribute('data-label')}
if(t.classList.contains('build-step')&&b){b.setAttribute('data-step',t.getAttribute('data-step'));if(bl)bl.textContent=t.getAttribute('data-label')}})},{rootMargin:'-45% 0px -45% 0px'});
d.querySelectorAll('.story-step,.build-step').forEach(function(e){io2.observe(e)});
}else{var b2=d.querySelector('[data-build]');if(b2)b2.setAttribute('data-step','7')}
var c=d.querySelector('[data-calc]');if(c){var f=function(){var a=parseFloat(c.querySelector('[data-a]').value)||0,bb=parseFloat(c.querySelector('[data-b]').value)||0;c.querySelector('[data-out]').textContent=Math.round(a*bb).toLocaleString('pt-BR')+' vassouras'};c.addEventListener('input',f);f()}
var m=d.querySelector('[data-mapa]');if(m){var card=m.querySelector('[data-card]');m.querySelectorAll('.pin').forEach(function(p){var s=function(){card.innerHTML='<b>'+p.getAttribute('data-n')+'</b>: '+p.getAttribute('data-v')+'. <a href="'+p.getAttribute('href')+'">Ver a página</a>'};p.addEventListener('mouseenter',s);p.addEventListener('focus',s)})}
})();</script>'''

# ---- idiomas
def _key(s): return ''.join(ch for ch in _ud.normalize('NFD', s.lower()) if _ud.category(ch) != 'Mn')
_idi = sorted(json.load(open(f'{RESEARCH}/wikt_broom_pt.json')), key=lambda o: _key(o['pt']))
def _w(wd):
    w, tr = wd; return esc(w) + (f' <i>({esc(tr)})</i>' if tr else '')
IDI_HTML = '<ul class="idiomas">' + ''.join(f'<li><b>{esc(o["pt"][0].upper() + o["pt"][1:])}</b><span lang="{esc(o["code"])}">{", ".join(_w(x) for x in o["words"])}</span></li>' for o in _idi) + '</ul>'

# ---- mapa
_paths = json.load(open(f'{RESEARCH}/world_paths.json'))
def _proj(lon, lat): return round((lon + 180) / 360 * 1000), round((85 - lat) / 360 * 1000)
_ON = {w['code'] for w in WORLD}
def _intpath(dd):
    out = []
    for poly in dd.split('M')[1:]:
        pts = []
        for pr in poly.rstrip('Z').split(' '):
            x, y = pr.split(','); x = round(float(x)); y = round(float(y) - 5 / 180 * 500 * 0 ) ; pts.append((x, y))
        # re-project lat window: stored y used 90..-90 over 500px; convert to 85-top over 1000/360 scale
        pts = [(x, round((y / 500 * 180 - 5) * 1000 / 360)) for x, y in pts]
        sp = [pts[0]]
        for p in pts[1:]:
            if p != sp[-1]: sp.append(p)
        if len(sp) > 2: out.append('M' + ' '.join(f'{x},{y}' for x, y in sp) + 'Z')
    return ''.join(out)
_PIN = {'BR':(-51,-10),'US':(-98,39),'MX':(-102,23),'GB':(-2,53),'DE':(10,51),'IT':(12.5,42.5),'SE':(16,62),'RU':(45,56),'JP':(138,36),'CN':(104,35),
        'KR':(128,36.5),'VN':(106,16),'PH':(122,12),'IN':(79,22),'NG':(8,9.5),'MA':(-6,32)}
_VN = {'BR':'vassoura de piaçava, de pelo e de nylon','US':'broom de sorgo e vassoura achatada','MX':'escoba de mijo e escobeta de raiz','GB':'besom de galhos','DE':'Besen',
       'IT':'scopa di saggina, de sorgo','SE':'kvast de bétula','RU':'vénik e metlá','JP':'hōki de sorgo, shuro e bambu','CN':'sàozhou de bambu e de sorgo','KR':'bitjaru, de sorgo',
       'VN':'chổi đót, de capim','PH':'walis tingting e walis tambo','IN':'jhaadu de capim e de coqueiro','NG':'igbale de nervura de palmeira','MA':'vassoura de palma doum'}
_RING = {'CN':(104,35),'LK':(80.7,7.8),'ID':(117,-2),'MX':(-102,23),'RS':(21,44)}
_svg = '<svg viewBox="0 0 1000 403" role="img" aria-labelledby="mapa-t"><title id="mapa-t">Mapa-múndi com os países que têm página de vassoura</title>'
_svg += ''.join(f'<path class="land{" on" if iso in _ON else ""}" d="{_intpath(dd)}"/>' for iso, dd in _paths)
_svg += ''.join(f'<circle class="ring" cx="{_proj(*ll)[0]}" cy="{_proj(*ll)[1]}" r="13"><title>Grande exportador</title></circle>' for ll in _RING.values())
_svg += ''.join(f'<a class="pin" href="/mundo/{w["slug"]}" data-n="{esc(w["nome"])}" data-v="{esc(_VN[w["code"]])}"><circle class="pin__hit" cx="{_proj(*_PIN[w["code"]])[0]}" cy="{_proj(*_PIN[w["code"]])[1]}" r="16"/><circle cx="{_proj(*_PIN[w["code"]])[0]}" cy="{_proj(*_PIN[w["code"]])[1]}" r="6.5"/><title>{esc(w["nome"])}: {esc(_VN[w["code"]])}</title></a>' for w in WORLD)
_svg += '</svg>'
MAPA_HTML = (f'<div class="mapa" data-mapa>{_svg}<p class="mapa__card" data-card>Passe o mouse ou toque num ponto.</p></div>'
             '<ul class="mapa__list">' + ''.join(f'<li><a href="/mundo/{w["slug"]}">{esc(w["nome"])}</a>: {esc(_VN[w["code"]])}</li>' for w in WORLD) + '</ul>')
