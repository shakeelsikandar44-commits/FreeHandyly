/* FreeHandyly - landing page presets.
   The dedicated pages (for example "LTC to PKR" or "Instagram story resizer") re-use the normal tool and only open it
   with the right values. The preset is read from <main data-landing='{"kind": ...}'>. Anything that cannot be found is
   skipped, so the tool always keeps working with its normal defaults. */
(function () {
  'use strict';
  var main = document.getElementById('main'); if (!main) { return; }
  var cfg; try { cfg = JSON.parse(main.getAttribute('data-landing') || ''); } catch (e) { return; }
  if (!cfg || !cfg.kind) { return; }

  function fire(el, names) { names.forEach(function (n) { el.dispatchEvent(new Event(n, { bubbles: true })); }); }
  function setValue(id, value) {
    var el = document.getElementById(id); if (!el) { return false; }
    if (el.tagName === 'SELECT' && !el.querySelector('option[value="' + value + '"]')) { return false; }
    el.value = String(value); fire(el, ['input', 'change']); return true;
  }

  try {
    if (cfg.kind === 'crypto') {
      setValue('cc-from', cfg.from); setValue('cc-to', cfg.to); setValue('cc-amount', cfg.amount);
    } else if (cfg.kind === 'resizer') {
      setValue('rs-preset', cfg.index);
      if (cfg.fit) { setValue('rs-fit', cfg.fit); }
    } else if (cfg.kind === 'video') {
      var btns = document.querySelectorAll('.vt-presets .btn');
      for (var i = 0; i < btns.length; i++) {
        if (btns[i].getAttribute('data-w') === String(cfg.w) && btns[i].getAttribute('data-h') === String(cfg.h)) { btns[i].click(); break; }
      }
    } else if (cfg.kind === 'tab') {
      var tab = document.querySelector('.tool-tab[data-tab="' + cfg.tab + '"]'); if (tab) { tab.click(); }
    } else if (cfg.kind === 'percentage') {
      var card = document.querySelector('.calc-card[data-calc="' + cfg.first + '"]');
      var col = card && card.parentElement, row = col && col.parentElement;
      if (row && col !== row.firstElementChild) { row.insertBefore(col, row.firstElementChild); }
    } else if (cfg.kind === 'bmi') {
      if (cfg.units) { setValue('bmi-units', cfg.units); }
    }
  } catch (e) { /* the tool still works with its own defaults */ }
})();
