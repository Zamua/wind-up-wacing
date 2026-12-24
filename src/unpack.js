// A picture for the graphics card, a strip at a time. Unpacking 4096 x 4096 points and handing them over in one go takes a tenth of a second or two, and for as long nothing moves. So a worker unpacks it, turns it upside down (the graphics card counts from the bottom) and cuts it up, and whoever drives past takes one strip per frame.
const helper = port => {   // on its own over there: it can't use anything from out here
  const P = new Map(); let cv = null, g = null;
  port.onmessage = async ({ data: m }) => {
    try {
      if (m.b) { const im = await createImageBitmap(m.b), k = Math.min(1, m.mx / Math.max(im.width, im.height)), w = Math.floor(im.width * k), h = Math.floor(im.height * k); P.set(m.id, { im, w, h }); port.postMessage({ id: m.id, w, h }); }
      else if (m.n) {
        const q = P.get(m.id); if (!q) return; const { im, w, h } = q; if (!cv || cv.width !== w || cv.height !== m.n) { if (typeof OffscreenCanvas === 'undefined') { cv = document.createElement('canvas'); cv.width = w; cv.height = m.n; } else cv = new OffscreenCanvas(w, m.n); g = cv.getContext('2d', { willReadFrequently: true }); }
        g.setTransform(1, 0, 0, -1, 0, h - m.y); g.imageSmoothingEnabled = w !== im.width; g.imageSmoothingQuality = 'medium'; g.drawImage(im, 0, 0, w, h); const d = g.getImageData(0, 0, w, m.n).data.buffer; port.postMessage({ id: m.id, y: m.y, d }, [d]);
      } else { const q = P.get(m.id); if (q) q.im.close(); P.delete(m.id); }
    } catch (e) { port.postMessage({ id: m.id, no: String(e) }); }
  };
};
const live = new Map(); let to = null, n = 0; const hear = ({ data: m }) => { const j = live.get(m.id); if (j) j.hear(m); };
// the same work out here, where no worker can be had
const local = () => { const port = { postMessage: data => hear({ data }) }; helper(port); to = { near: true, postMessage: data => port.onmessage({ data }) }; };
const start = () => { try { const w = to = new Worker(URL.createObjectURL(new Blob([`(${helper})(self)`], { type: 'text/javascript' }))); w.onmessage = hear; w.onerror = () => { if (to === w) fail(); }; } catch { local(); } };
const fail = () => { to.terminate(); local(); for (const j of [...live.values()]) j.begin(); };
class Unpack {
  constructor(b, mx, area) { Object.assign(this, { id: ++n, b, mx, area, w: 0, h: 0, bad: null, got: new Map(), next: 0, asked: 0, out: 0 }); live.set(this.id, this); this.begin(); }
  begin() { this.asked = this.next; this.out = 0; this.got.clear(); to.postMessage({ id: this.id, b: this.b, mx: this.mx }); }
  // two strips wait, no more
  ahead() { const rows = Math.max(1, Math.floor(this.area / this.w)); while (this.asked < this.h && this.got.size + this.out < 2) { const y = this.asked, k = Math.min(rows, this.h - y); this.asked += k; this.out++; to.postMessage({ id: this.id, y, n: k }); } }
  hear(m) { if (m.no) { if (!to.near) return fail(); this.bad = new Error(m.no); } else if (m.w) { this.w = m.w; this.h = m.h; this.ahead(); } else { this.out--; this.got.set(m.y, new Uint8Array(m.d)); } }
  // the strip that begins at row y, or null while it isn't there yet
  take(y) { const d = this.got.get(y); if (!d) return null; this.got.delete(y); this.next = y + d.length / 4 / this.w; this.ahead(); return d; }
  close() { live.delete(this.id); to.postMessage({ id: this.id }); }
}
// b: the packed picture, mx: no larger than this, area: how many points a strip has. w and h are 0 until it is open
export const unpack = (b, mx, area = 1 << 20) => { if (!to) start(); return new Unpack(b, mx, area); };
