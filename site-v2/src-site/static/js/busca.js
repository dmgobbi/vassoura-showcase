/* vassoura.com.br, busca da home: acentos, sinônimos, erros de digitação, cartões com
   imagem. Nunca termina vazia: se nada combina bem, mostra o que mais chega e jogos ou
   páginas conhecidos. Sem template literals (o minificador do build não os aceita). */
(function (root) {
  'use strict';

  var GENERIC = { vassoura: 1, vassouras: 1, broom: 1, brooms: 1, escoba: 1, escobas: 1 };
  var STOP = {
    a: 1, o: 1, os: 1, as: 1, um: 1, uma: 1, uns: 1, umas: 1,
    de: 1, da: 1, do: 1, das: 1, dos: 1, e: 1, ou: 1, mas: 1,
    em: 1, na: 1, no: 1, nas: 1, nos: 1, num: 1, numa: 1,
    por: 1, para: 1, pra: 1,
    com: 1, sem: 1, sob: 1, entre: 1, ate: 1, se: 1, sua: 1, seu: 1, suas: 1, seus: 1,
    que: 1, nao: 1, ja: 1, so: 1, isso: 1, isto: 1, esse: 1, essa: 1, esses: 1, essas: 1,
    aquele: 1, aquela: 1, aquilo: 1, muito: 1, pouco: 1, mais: 1, menos: 1,
    the: 1, of: 1, and: 1, to: 1, in: 1, is: 1, it: 1, on: 1
  };
  /* Same groups as vsite/search.py, used to expand the typed query. */
  var GROUPS = [
    ['vassoura', 'vassouras', 'broom', 'brooms', 'escoba', 'escobas', 'balai', 'hoki', 'besom', 'broomstick'],
    ['rodo', 'rodos', 'squeegee', 'puxaagua', 'puxador'],
    ['pa', 'pas', 'dustpan', 'recolhedor', 'pazinha'],
    ['cerda', 'cerdas', 'fibra', 'fibras', 'fio', 'fios', 'tufo', 'tufos', 'bristle', 'bristles'],
    ['piacava', 'piassava', 'piacaba', 'attalea', 'piacaveira'],
    ['varrer', 'varre', 'varri', 'varrendo', 'varredura', 'varredoura', 'sweep', 'sweeping', 'sweeps'],
    ['pelo', 'pelos', 'pelame', 'pelucia'],
    ['nylon', 'nailon', 'sintetico', 'sinteticos'],
    ['porcelanato', 'porcelanatos', 'ceramica', 'ceramicas'],
    ['emborrachada', 'emborrachadas', 'borracha', 'silicone'],
    ['bruxa', 'bruxas', 'witch', 'witches', 'potter', 'hogwarts', 'nimbus'],
    ['jogo', 'jogos', 'game', 'games', 'brinquedo', 'brinquedos', 'quiz'],
    ['musica', 'musicas', 'cancao', 'cancoes', 'som', 'audio', 'forro', 'hino', 'song', 'songs'],
    ['zoom', 'atomo', 'atomos', 'quantum', 'quark', 'quarks', 'planck', 'celula', 'celulas', 'microscopio'],
    ['cabo', 'cabos', 'haste', 'hastes', 'handle'],
    ['mop', 'mops', 'esfregao', 'esfrego'],
    ['quintal', 'calcada', 'jardim', 'garagem', 'rua'],
    ['poeira', 'poeiras', 'dust', 'po'],
    ['pet', 'cachorro', 'cachorros', 'gato', 'gatos', 'animal']
  ];
  var SYN = {};
  GROUPS.forEach(function (g) {
    g.forEach(function (w) { SYN[w] = g; });
  });

  var ACCENT = new RegExp('[\\u0300-\\u036f]', 'g');
  var SPLIT = new RegExp('[^a-z0-9]+');

  function fold(s) {
    return String(s).normalize('NFD').replace(ACCENT, '').toLowerCase();
  }

  function tokens(s) {
    return fold(s).split(SPLIT).filter(function (t) { return t.length > 0; });
  }

  function queryTokens(s) {
    return tokens(s).filter(function (t) { return t.length > 1 && !STOP[t]; });
  }

  function dist(a, b) {
    if (a === b) return 0;
    var i, j, prev, cur, tmp;
    if (Math.abs(a.length - b.length) > 2) return 99;
    prev = [];
    for (j = 0; j <= b.length; j++) prev[j] = j;
    for (i = 1; i <= a.length; i++) {
      cur = [i];
      for (j = 1; j <= b.length; j++) {
        cur[j] = a.charAt(i - 1) === b.charAt(j - 1)
          ? prev[j - 1]
          : 1 + Math.min(prev[j], cur[j - 1], prev[j - 1]);
      }
      prev = cur;
    }
    return prev[b.length];
  }

  function allowedDist(n) {
    return n >= 7 ? 2 : 1;
  }

  function wordHit(word, token) {
    if (word === token) return 'exact';
    if (token.length >= 3 && word.length >= 3 && word.indexOf(token) === 0) return 'prefix';
    if (token.length >= 4 && word.length >= 4 && token.indexOf(word) === 0) return 'prefix';
    if (token.length >= 4 && Math.abs(word.length - token.length) <= allowedDist(token.length) &&
        dist(word, token) <= allowedDist(token.length)) return 'fuzzy';
    return '';
  }

  function bestHit(words, token) {
    var i, k, best = '';
    for (i = 0; i < words.length; i++) {
      k = wordHit(words[i], token);
      if (k === 'exact') return 'exact';
      if (k === 'prefix') best = best || 'prefix';
      else if (k === 'fuzzy' && best !== 'prefix') best = 'fuzzy';
    }
    return best;
  }

  function expand(toks) {
    var out = [], seen = {}, i, t, g, j, w;
    for (i = 0; i < toks.length; i++) {
      t = toks[i];
      if (!seen[t]) { seen[t] = 1; out.push(t); }
      g = SYN[t];
      if (g) {
        for (j = 0; j < g.length; j++) {
          w = g[j];
          if (!seen[w]) { seen[w] = 1; out.push(w); }
        }
      }
    }
    return out;
  }

  function prepare(items) {
    return items.map(function (e) {
      var title = tokens(e.t || '');
      var desc = tokens(e.d || '');
      var body = tokens(e.w || '');
      return { e: e, title: title, desc: desc, body: body };
    });
  }

  function scorePrepared(p, qtoks) {
    var s = 0, hits = 0, i, tok, h, w;
    for (i = 0; i < qtoks.length; i++) {
      tok = qtoks[i];
      w = GENERIC[tok] ? 0.25 : 1;
      h = bestHit(p.title, tok);
      if (h === 'exact') { s += 10 * w; hits++; continue; }
      if (h === 'prefix') { s += 6 * w; hits++; continue; }
      if (h === 'fuzzy') { s += 5 * w; hits++; continue; }
      h = bestHit(p.desc, tok);
      if (h === 'exact') { s += 4 * w; hits++; continue; }
      if (h === 'prefix' || h === 'fuzzy') { s += 2 * w; hits++; continue; }
      h = bestHit(p.body, tok);
      if (h === 'exact') { s += 2 * w; hits++; continue; }
      if (h === 'prefix' || h === 'fuzzy') { s += 1 * w; hits++; }
    }
    return { s: s, hits: hits };
  }

  function search(items, query) {
    var raw = String(query || '').trim();
    if (!raw) return { mode: 'empty', note: '', hits: [] };
    var base = queryTokens(raw);
    var specific = base.filter(function (t) { return !GENERIC[t]; });
    var use = expand(specific.length ? specific : base);
    var prep = prepare(items);
    var scored = prep.map(function (p) {
      var r = use.length ? scorePrepared(p, use) : { s: 0, hits: 0 };
      return { e: p.e, s: r.s, hits: r.hits };
    });
    scored.sort(function (a, b) { return b.s - a.s; });

    var genericOnly = base.length > 0 && specific.length === 0;
    var popular = items.filter(function (e) { return e.p; }).sort(function (a, b) { return a.p - b.p; });
    var orig = specific.length ? specific : base;
    function coversAll(p) {
      var i, j, variants, tok, covered, hit;
      for (i = 0; i < orig.length; i++) {
        tok = orig[i];
        variants = expand([tok]);
        hit = false;
        for (j = 0; j < variants.length; j++) {
          if (bestHit(p.title, variants[j]) || bestHit(p.desc, variants[j]) || bestHit(p.body, variants[j])) {
            hit = true; break;
          }
        }
        if (!hit) return false;
      }
      return orig.length > 0;
    }
    var strong = scored.filter(function (x) { return x.s >= 3 && x.hits > 0 && coversAll(prep.find(function (p) { return p.e === x.e; })); });

    if (genericOnly) {
      return {
        mode: 'popular',
        note: 'Portas de entrada, jogos e o zoom:',
        hits: popular.slice(0, 8)
      };
    }
    if (strong.length) {
      return {
        mode: 'ok',
        note: '',
        hits: strong.slice(0, 8).map(function (x) { return x.e; })
      };
    }
    var weak = scored.filter(function (x) { return x.s > 0; }).slice(0, 4).map(function (x) { return x.e; });
    var seen = {};
    weak.forEach(function (e) { seen[e.h] = 1; });
    popular.forEach(function (e) {
      if (!seen[e.h] && weak.length < 8) { seen[e.h] = 1; weak.push(e); }
    });
    return {
      mode: 'fallback',
      note: 'Essa não varreu nada com essas palavras. O que mais chega, e uns jogos:',
      hits: weak
    };
  }

  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text) n.textContent = text;
    return n;
  }

  function render(box, result) {
    box.replaceChildren();
    if (result.mode === 'empty') { box.hidden = true; return; }
    box.hidden = false;
    if (result.note) box.appendChild(el('li', 'ask__note', result.note));
    result.hits.forEach(function (e) {
      var li = el('li', 'ask__card');
      var a = document.createElement('a');
      a.href = e.h;
      if (e.i) {
        var img = document.createElement('img');
        img.src = e.i;
        img.alt = '';
        img.width = e.iw || 480;
        img.height = e.ih || 480;
        img.loading = 'lazy';
        img.decoding = 'async';
        a.appendChild(img);
      } else {
        a.appendChild(el('span', 'ask__ph', ''));
      }
      a.appendChild(el('span', 'ask__k', e.k || 'Página'));
      a.appendChild(el('strong', '', e.t));
      if (e.d) a.appendChild(el('span', 'ask__d', e.d));
      li.appendChild(a);
      box.appendChild(li);
    });
  }

  function bind() {
    var form = document.querySelector('[data-ask]');
    if (!form) return;
    var input = form.querySelector('input');
    var box = form.querySelector('[data-results]');
    var node = form.querySelector('[data-index]');
    if (!input || !box || !node) return;
    var items = [];
    try { items = JSON.parse(node.textContent || '[]'); } catch (err) { items = []; }
    function run(q) { render(box, search(items, q)); }
    input.addEventListener('input', function () { run(input.value); });
    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      run(input.value);
      var first = box.querySelector('a');
      if (first) first.focus();
    });
    var q = new URLSearchParams(location.search).get('q');
    if (q) { input.value = q; run(q); }
  }

  root.VASSOURA_BUSCA = { fold: fold, tokens: tokens, queryTokens: queryTokens, search: search, dist: dist };

  if (typeof document !== 'undefined') {
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', bind);
    else bind();
  }
})(typeof window !== 'undefined' ? window : globalThis);
