/* Click-to-play YouTube: <a class="yt__play" data-yt="ID"> becomes a youtube-nocookie iframe only after a tap. */
document.addEventListener('click', function (ev) {
  var a = ev.target.closest && ev.target.closest('a.yt__play[data-yt]');
  if (!a || ev.metaKey || ev.ctrlKey || ev.shiftKey) return;
  ev.preventDefault();
  var f = document.createElement('iframe');
  f.src = 'https://www.youtube-nocookie.com/embed/' + encodeURIComponent(a.dataset.yt) + '?autoplay=1&rel=0&playsinline=1';
  f.title = a.dataset.title || 'Vídeo do YouTube';
  f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
  f.allowFullscreen = true;
  f.loading = 'lazy';
  f.className = 'yt__frame';
  a.replaceWith(f);
  f.focus();
});
