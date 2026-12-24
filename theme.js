/* Seanchaí Taighde · Research Seanchaí: the dark and light button of every page, as on the Free Form site.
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
  device.addEventListener('change', paint);                                                     // the device changes, and nothing is chosen
  window.addEventListener('storage', (e) => { if (e.key === KEY) { chosen = e.newValue; paint(); } });   // chosen in another tab
})();
