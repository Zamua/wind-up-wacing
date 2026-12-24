// The name in wooden blocks. The first time it is seen it still says Racing: then a W shoves the R from behind until it falls off, towards you and out of the picture. A tap on the blocks plays it again.
// data/title.bin holds little pictures of only what changed, data/title.json where they go: { w, h, fps, hold, f: [[offset, length, x, y, (the next patch) ...], ...], cues: [[second, sound, options], ...] }
import { load, at } from './load.js'; import { sfx } from './audio.js';
const c = document.createElement('canvas'), g = c.getContext('2d'), calm = matchMedia('(prefers-reduced-motion: reduce)'); let J, B, end, ready = null, seen = false, on = false;   // one canvas for good: the menu may be drawn again while it plays
const pic = (o, n) => createImageBitmap(new Blob([new Uint8Array(B, o, n)], { type: 'image/webp' })), all = f => Promise.all(Array.from({ length: f.length / 4 }, (_, k) => pic(f[k * 4], f[k * 4 + 1])));
const get = () => ready ||= Promise.all([load('data/title.json', 'json'), load('data/title.bin'), new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = no; i.src = at('img/title.webp'); })]).then(a => { [J, B, end] = a; }).catch(e => { ready = null; throw e; });
const still = () => { seen = true; c.width = end.naturalWidth; c.height = end.naturalHeight; g.drawImage(end, 0, 0); }, rest = () => { on = false; still(); };   // the finished name: same width, only shorter, since nothing falls any more
const put = (f, L) => L.forEach((b, k) => { const x = f[k * 4 + 2], y = f[k * 4 + 3]; g.clearRect(x, y, b.width, b.height); g.drawImage(b, x, y); b.close(); });
export const titleReady = () => get().catch(() => { });   // start fetching while the house loads
export async function title(el) {
  el.append(c); el.onclick = () => { if (!on && J && c.isConnected) { sfx('ui'); play().catch(rest); } }; if (on) return; on = true;
  try { await get(); if (!c.isConnected) on = false; else if (seen || calm.matches) rest(); else await play(); } catch (e) { on = false; console.warn('title', e); el.classList.add('plain'); }
}
async function play() {
  on = true; const F = J.f, N = F.length, Q = new Map(), want = i => { for (let k = i; k < Math.min(N, i + 10); k++) if (!Q.has(k)) Q.set(k, all(F[k])); }, first = await all(F[0]); c.width = J.w; c.height = J.h; put(F[0], first); want(1); let i = 1, t0 = 0, last = 0, cue = 0;
  const tick = async now => {
    if (!c.isConnected) { for (const p of Q.values()) p.then(L => L.forEach(b => b.close()), () => { }); return rest(); }   // left the title screen
    if (!t0) t0 = now; else if (now - last > 200) t0 += now - last - 33; last = now; const t = (now - t0) / 1000;   // a hitch makes it wait, not skip
    for (; cue < J.cues.length && t >= J.cues[cue][0]; cue++) if (t - J.cues[cue][0] < .15) sfx(J.cues[cue][1], J.cues[cue][2]);
    try { if (i < N) { for (; i < N && i <= (t - J.hold) * J.fps + 1; i++) { want(i); put(F[i], await Q.get(i)); Q.delete(i); } if (i >= N) still(); } } catch { return rest(); }
    if (i >= N && cue >= J.cues.length) on = false; else requestAnimationFrame(tick);   // the R is still heard landing after the last picture
  }; requestAnimationFrame(tick);
}
