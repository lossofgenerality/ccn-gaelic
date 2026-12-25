/* Seanchaí Taighde · Research Seanchaí: the top bar of every page: the dark and light button, as on the Free Form site, and the arrows of the menu.
   The page starts as the device is set; once the reader has chosen, the choice is kept in this browser and holds on every page.
   Loaded in the <head>, before anything is drawn, so that no page flashes in the wrong colours. © 2026 Computational Classnotes · CC BY-NC-SA 4.0 */
(function () {
  'use strict';
  const root = document.documentElement, KEY = 'ga-theme', device = matchMedia('(prefers-color-scheme: dark)');
  let chosen = null; try { chosen = localStorage.getItem(KEY); } catch (e) {}
  const btn = () => document.getElementById('themeBtn');
  function paint() {
    const dark = chosen ? chosen === 'dark' : device.matches;
    root.classList.toggle('dark', dark);
    const m = document.querySelector('meta[name="theme-color"]'); if (m) m.content = dark ? '#121417' : '#FA8F2B';
    const b = btn(); if (!b) return;
    b.textContent = dark ? '☀️' : '🌙';
    b.title = dark ? 'Light mode · Mód geal' : 'Dark mode · Mód dorcha'; b.setAttribute('aria-label', b.title);
  }
  paint();
  document.addEventListener('DOMContentLoaded', () => {
    paint();
    if (btn()) btn().onclick = () => { chosen = root.classList.contains('dark') ? 'light' : 'dark'; try { localStorage.setItem(KEY, chosen); } catch (e) {} paint(); };
  });
  /* The menu scrolls sideways where it is wider than the screen; an arrow at either edge shows that there is more, and brings it when pressed. */
  document.addEventListener('DOMContentLoaded', () => {
    const nav = document.querySelector('header.top nav'); if (!nav) return;
    const arrow = (side, sign, way) => { const b = document.createElement('button'); b.type = 'button'; b.className = 'edge ' + side; b.textContent = sign;
      b.tabIndex = -1; b.setAttribute('aria-hidden', 'true');                                   // the keyboard and screen readers reach every item without it
      b.onclick = () => nav.scrollBy({ left: way * nav.clientWidth * 0.7, behavior: root.classList.contains('fast') || matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' }); return b; };
    const prev = arrow('prev', '‹', -1), next = arrow('next', '›', 1); nav.prepend(prev); nav.append(next);
    const look = () => { prev.classList.toggle('on', nav.scrollLeft > 4); next.classList.toggle('on', nav.scrollLeft + nav.clientWidth < nav.scrollWidth - 4); };
    const here = nav.querySelector('a.on'); if (here) here.scrollIntoView({ block: 'nearest', inline: 'nearest' });
    nav.addEventListener('scroll', look, { passive: true }); new ResizeObserver(look).observe(nav); look();
    if (document.fonts) document.fonts.ready.then(look);
  });
  device.addEventListener('change', paint);                                                     // the device changes, and nothing is chosen
  window.addEventListener('storage', (e) => { if (e.key === KEY) { chosen = e.newValue; paint(); } });   // chosen in another tab
})();
