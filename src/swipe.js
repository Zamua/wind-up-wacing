// The whole screen for a link opened in the browser of a phone. The same file in all four games.
// First choice: the browser's own full screen, from the first tap. An iPhone that has none puts its bars away while a page scrolls. The games never scroll, so there the page gets some length for one swipe up.
// The length stays afterwards: taking it away would bring the bars back. The game lies still on top of it. In the app on the home screen there are no bars, and nothing here happens.
(() => {
  const root = document.documentElement, inApp = navigator.standalone === true || matchMedia('(display-mode:standalone),(display-mode:fullscreen)').matches;
  const real = root.requestFullscreen || root.webkitRequestFullscreen, can = document.fullscreenEnabled || document.webkitFullscreenEnabled, full = () => document.fullscreenElement || document.webkitFullscreenElement;
  if (inApp || window.top !== window || !matchMedia('(pointer:coarse)').matches) return;
  // ask the browser, not the name of the phone: where it can fill the screen, a tap does it, and browsers only allow it from a tap. A swipe down can end it in the middle of a fight, so the next tap brings it back
  if (real && can) {
    let asked = -1e9; const go = e => { const t = performance.now(); if (full() || t - asked < 700 || /^(INPUT|TEXTAREA|SELECT)$/.test(document.activeElement?.tagName || '') || e.target?.closest?.('input,textarea,select')) return; asked = t; try { real.call(root, { navigationUI: 'hide' })?.catch?.(() => { asked = -1e9; }); } catch { asked = -1e9; } };
    for (const k of ['touchend', 'click']) addEventListener(k, go, { capture: true, passive: true }); return;
  }
  if (!/iPhone|iPod/.test(navigator.userAgent) && !(/Macintosh/.test(navigator.userAgent) && navigator.maxTouchPoints > 1)) return;
  const css = document.createElement('style'); css.textContent = `
html.long{position:static!important;height:calc(200vh + 400px)!important;overflow:hidden auto!important;scrollbar-width:none}html.long::-webkit-scrollbar{display:none}html.long>body{position:fixed!important;inset:0!important;height:auto!important}
html.swipe,html.swipe #swipe{touch-action:pan-y!important}html.swipe>body{pointer-events:none!important}
#tall{position:absolute;left:0;top:0;width:0;height:100vh;height:100lvh;visibility:hidden;pointer-events:none}
#swipe{position:fixed;inset:0;height:100vh;height:100lvh;z-index:2147483000;display:none;background:rgba(8,10,14,.9);color:#fff;font:700 22px/1.3 ui-rounded,system-ui,sans-serif;text-align:center;-webkit-user-select:none;user-select:none;-webkit-tap-highlight-color:transparent}html.swipe #swipe{display:block}
#swipe div{position:absolute;left:0;right:0;top:0;height:100vh;height:100svh;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px;padding:env(safe-area-inset-top) env(safe-area-inset-right) env(safe-area-inset-bottom) env(safe-area-inset-left);box-sizing:border-box}
#swipe svg{width:64px;height:84px;animation:swipe 1.5s ease-in-out infinite}@keyframes swipe{0%{transform:translateY(26px);opacity:0}35%{opacity:1}100%{transform:translateY(-26px);opacity:0}}
#swipe button{font:600 16px system-ui,sans-serif;color:#fff;opacity:.75;background:none;border:0;padding:14px 28px;min-height:48px;touch-action:pan-y}`; document.head.append(css);
  // beside the body, not in it: the body holds every swipe back
  const tall = document.createElement('i'), card = document.createElement('div'); tall.id = 'tall'; card.id = 'swipe';
  card.innerHTML = '<div><svg viewBox="0 0 64 84" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"><path d="M32 78V10M10 32L32 10l22 22"/></svg>Swipe up for full screen<button>Skip</button></div>'; root.append(tall, card);
  let on = false, off = false, from = 0, wait = 0, soon = 0;
  const bars = () => tall.offsetHeight - innerHeight > 8, turn = () => { const e = document.getElementById('turn'); return !!e && getComputedStyle(e).display !== 'none'; }, typing = () => /^(INPUT|TEXTAREA)$/.test(document.activeElement?.tagName || '');
  const hide = () => { on = false; clearTimeout(wait); root.classList.remove('swipe'); };
  const show = () => { if (on || off || typing() || turn() || !bars()) return; on = true; root.classList.add('long', 'swipe'); scrollTo(0, 0); from = scrollY; };
  const later = ms => { clearTimeout(soon); soon = setTimeout(show, ms); };
  // the bars are gone: play. The page has moved and they are still there: this browser keeps them, so don't ask again
  const look = () => { if (!on) return; if (!bars() || turn()) { hide(); return; } if (scrollY - from > 60) { clearTimeout(wait); wait = setTimeout(() => { if (!on) return; off = bars(); hide(); }, 1200); } };
  addEventListener('scroll', look, { passive: true }); addEventListener('resize', look); window.visualViewport?.addEventListener('resize', look);
  card.querySelector('button').addEventListener('click', () => { off = true; hide(); });
  for (const k of ['touchstart', 'touchmove', 'touchend', 'pointerdown', 'pointerup', 'click']) card.addEventListener(k, e => e.stopPropagation(), { passive: true });
  // turning the phone brings the bars back, and so may coming back to the page
  addEventListener('orientationchange', () => { if (on) hide(); later(900); }); document.addEventListener('visibilitychange', () => { if (!document.hidden) later(900); }); later(350);
})();
