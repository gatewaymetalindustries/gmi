// Shared page behaviour: nav colour over the intro, mobile menu, reveals.
(function () {
  var nav = document.querySelector('.nav');
  var intro = document.querySelector('[data-intro]');

  // Over the intro the nav is transparent (light text on dark intros); after it, a solid bar
  function navState() {
    var over = intro && intro.getBoundingClientRect().bottom > 72;
    nav.classList.toggle('solid', !over);
    nav.classList.toggle('over-dark', !!over && intro.dataset.intro === 'dark');
  }
  addEventListener('scroll', navState, { passive: true });
  navState();

  // Mobile menu
  var btn = document.querySelector('.menu-btn'), sheet = document.getElementById('sheet');
  if (btn && sheet) {
    var close = sheet.querySelector('.sheet-close');
    sheet.setAttribute('inert', '');
    btn.addEventListener('click', function () {
      sheet.classList.add('open'); sheet.removeAttribute('inert'); btn.setAttribute('aria-expanded', 'true');
      document.body.style.overflow = 'hidden'; setTimeout(function () { close.focus(); }, 60);
    });
    function shut() {
      sheet.classList.remove('open'); sheet.setAttribute('inert', ''); btn.setAttribute('aria-expanded', 'false');
      document.body.style.overflow = ''; btn.focus();
    }
    close.addEventListener('click', shut);
    addEventListener('keydown', function (e) { if (e.key === 'Escape' && sheet.classList.contains('open')) shut(); });
  }

  // Reveal on scroll
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
  }, { rootMargin: '0px 0px -8% 0px' });
  document.querySelectorAll('.reveal').forEach(function (el) { io.observe(el); });

  // ?shot: settle everything for still screenshots
  if (/[?&]shot/.test(location.search)) document.documentElement.classList.add('shot');
})();
