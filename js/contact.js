// Contact form: checks the fields, then opens WhatsApp or email with the message filled in.
(function () {
  var form = document.getElementById('enquiry'), via = 'wa';
  form.querySelectorAll('[data-via]').forEach(function (b) { b.addEventListener('click', function () { via = b.dataset.via; }); });
  var val = function (id) { return document.getElementById(id).value.trim(); };
  var mark = function (id, bad) { document.getElementById(id).classList.toggle('bad', bad); };
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var name = val('name'), phone = val('phone'), email = val('email'), msg = val('msg');
    var badEmail = !!email && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);
    mark('f-name', !name); mark('f-phone', !phone && !email); mark('f-email', badEmail || (!phone && !email)); mark('f-msg', !msg);
    var first = form.querySelector('.field.bad input, .field.bad textarea');
    if (first) { first.focus(); return; }
    var text = ['Hello Gateway Metal Industries,', '', msg, '', 'Name: ' + name]
      .concat(val('company') ? ['Company: ' + val('company')] : [], phone ? ['Phone: ' + phone] : [], email ? ['Email: ' + email] : []).join('\n');
    if (via === 'email') location.href = 'mailto:sales@gatewaymetalindustries.com?subject=' + encodeURIComponent('Enquiry from ' + name) + '&body=' + encodeURIComponent(text);
    else window.open('https://wa.me/919769655152?text=' + encodeURIComponent(text), '_blank', 'noopener');
  });
  form.querySelectorAll('input, textarea').forEach(function (el) { el.addEventListener('input', function () { el.closest('.field').classList.remove('bad'); }); });
})();
