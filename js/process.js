// Process page: on wide screens the six stages slide sideways as you scroll down.
// On phones (or with reduced motion) they are a plain swipeable row.
(function () {
  var hs = document.querySelector('[data-hs]');
  if (!hs) return;
  var track = hs.querySelector('.hs-track'), bar = hs.querySelector('.hs-bar i');
  var wide = matchMedia('(min-width: 900px) and (prefers-reduced-motion: no-preference)');
  var span = 0;
  function size() {
    if (!wide.matches) { hs.classList.remove('pinned'); hs.style.height = ''; track.style.transform = ''; return; }
    hs.classList.add('pinned');
    span = Math.max(0, track.scrollWidth - innerWidth);
    hs.style.height = (innerHeight + span) + 'px';
    move();
  }
  function move() {
    if (!wide.matches) return;
    var top = -hs.getBoundingClientRect().top;
    var k = span > 0 ? Math.min(Math.max(top / span, 0), 1) : 0;
    track.style.transform = 'translate3d(' + (-k * span) + 'px,0,0)';
    if (bar) bar.style.transform = 'scaleX(' + k + ')';
  }
  addEventListener('scroll', move, { passive: true });
  addEventListener('resize', size);
  if (document.fonts) document.fonts.ready.then(size);
  size();
})();
