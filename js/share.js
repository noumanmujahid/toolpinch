/* ToolPinch: shareable result links.
   Reads ?fieldId=value from the URL into the calculator, and adds a "Copy link to this result" button
   that builds a link with every field the visitor changed. */
(function () {
  function fields(calc) {
    return Array.prototype.filter.call(calc.querySelectorAll('input[id],select[id],textarea[id]'), function (el) {
      return !/^(button|submit|file|hidden|reset)$/i.test(el.type) && !el.closest('.tp-share-wrap');
    });
  }
  function val(el) { return el.type === 'checkbox' || el.type === 'radio' ? (el.checked ? '1' : '0') : el.value; }
  function fire(el) {
    el.dispatchEvent(new Event('input', { bubbles: true }));
    el.dispatchEvent(new Event('change', { bubbles: true }));
  }
  function init() {
    var calc = document.querySelector('.mc-calculator');
    if (!calc) return;
    var list = fields(calc);
    if (!list.length) return;
    var defaults = {};
    list.forEach(function (el) { defaults[el.id] = val(el); });
    var q = new URLSearchParams(location.search), applied = false;
    list.forEach(function (el) {
      if (!q.has(el.id)) return;
      var v = q.get(el.id);
      if (el.type === 'checkbox' || el.type === 'radio') el.checked = v === '1';
      else if (el.tagName === 'SELECT') { if (Array.prototype.some.call(el.options, function (o) { return o.value === v; })) el.value = v; else return; }
      else el.value = v.slice(0, 200);
      applied = true;
    });
    if (applied) {
      list.forEach(function (el) { if (q.has(el.id)) fire(el); });
      var btn = calc.querySelector('button[data-action], button.mc-button');
      if (btn) btn.click();
    }
    var wrap = document.createElement('div');
    wrap.className = 'tp-share-wrap';
    wrap.style.cssText = 'grid-column:1/-1;display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin-top:8px';
    wrap.innerHTML = '<button type="button" class="tp-share" style="border:1px solid rgba(0,0,0,.2);background:#fff;border-radius:8px;padding:8px 12px;font:inherit;font-size:.9rem;cursor:pointer;color:#16325c">&#128279; Copy link to this result</button><span class="tp-share-msg" style="font-size:.85rem;opacity:.85;overflow-wrap:anywhere;min-width:0" aria-live="polite"></span>';
    calc.appendChild(wrap);
    var b = wrap.querySelector('button'), msg = wrap.querySelector('.tp-share-msg');
    b.addEventListener('click', function () {
      var p = new URLSearchParams();
      list.forEach(function (el) { var v = val(el); if (v !== defaults[el.id] && v !== '') p.set(el.id, v); });
      var url = location.origin + location.pathname + (p.toString() ? '?' + p.toString() : '');
      b.setAttribute('data-url', url);
      var done = function () { msg.textContent = 'Link copied. Anyone who opens it sees these numbers.'; };
      if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(url).then(done, function () { msg.textContent = url; });
      else msg.textContent = url;
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', function () { setTimeout(init, 0); });
  else setTimeout(init, 0);
})();
