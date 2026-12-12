/* Clínica da vassoura: cada cartão alterna entre o problema e o conserto. */
document.querySelectorAll('.clin-card').forEach(function (c) {
  var b = c.querySelector('.clin-btn'); if (!b) return;
  b.onclick = function () { var on = c.classList.toggle('consertado'); b.setAttribute('aria-pressed', on); b.textContent = on ? 'Ver o problema' : 'Consertar'; };
});
