// The fold-out map: four tours side by side on cut paper, a road of masking tape through sixteen photos. It is where you choose a tour, a single place, a free run, and (in a lobby) what everybody races.
import { save, keep } from './save.js'; import { ROOMS } from './rooms.js'; import { NAMES, champOf } from './match.js'; import { TOURS, stops, built, ready, done, isOpen, roomOpen, before, placeName, current, news } from './tours.js'; import { at } from './load.js'; import { sfx } from './audio.js'; import { fmt } from './ui.js'; import { MODES } from './modes.js';
const img = n => at(`img/${n}.webp`), $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)], TILT = [-2.6, 1.8, -1.2, 2.4, 1.4, -2, 2.6, -1.6], wait = ms => new Promise(r => setTimeout(r, ms));
export const howMany = n => ['no races', 'one race', 'two races', 'three races', 'four races'][n] || n + ' races', nth = n => n + (['', 'st', 'nd', 'rd'][n] || 'th');
export const pictures = () => { for (const n of ['tour_map', 'tour_road', 'tour_cover', 'tour_rose', 'pick_tours', 'room_living', 'room_kitchen', ...MODES.map(o => o.pic).filter(Boolean)]) { const i = new Image(); i.src = img(n); } };   // fetched while the title is on, so the next pages are there at once
const HEAD = { tour: 'Tours', one: 'Where to?', free: 'Free run', pick: 'Where do you race?' };
// kind: tour, one (single race), free, pick (the host chooses for a lobby). o.back, o.got: { t, place, better } right after a tour, o.now: what the lobby has chosen, o.choose(set)
export function mapScreen(ui, kind, o = {}) {
  const all = kind === 'pick', single = kind === 'one' || kind === 'free', cur = current(), fresh = kind === 'tour' ? news() : [], shut = t => !all && (built(t).length ? single ? !built(t).some(roomOpen) : !isOpen(t) || fresh.includes(t) : true);
  const photo = (t, r, k, p) => {
    const st = `left:${p[0] * 100}%;top:${p[1] * 100}%;--a:${TILT[(TOURS.indexOf(t) * 3 + k) % 8]}deg`;
    if (!ROOMS[r]) return `<div class="ph none" style="${st}"><svg viewBox="0 0 120 84" preserveAspectRatio="none"><path d="M4 6L117 3L115 80L5 82Z M2 9L116 7M118 5L113 82M112 79L3 80"/></svg><b>${placeName(r)}</b><small>Soon</small></div>`;
    const open = all || kind === 'tour' || roomOpen(r); if (!open) return `<div class="ph back_" style="${st}"><b>${placeName(r)}</b><small>Finish ${(before(t) || t).name}</small></div>`;
    const prize = kind !== 'free' && champOf(r), tag = kind === 'free' ? save.keys.includes(r) ? 'Key found' : 'Something glitters' : kind === 'tour' && done(t) && !save.best[r] ? 'New' : '', on = o.now && !o.now.cup && o.now.rooms[0] === r, E = kind === 'tour' ? 'div' : 'button';
    return `<${E} class="ph${on ? ' on' : ''}" data-r="${r}" style="${st}"><i><img src="${img('room_' + r)}" alt="">${kind === 'tour' ? `<em>${k + 1}</em>` : ''}${prize ? `<span class="tg win">Win ${NAMES[prize]}</span>` : ''}${tag ? `<span class="tg${tag === 'New' ? ' new' : tag === 'Key found' ? ' key' : ''}">${tag}</span>` : ''}${single && save.best[r] ? `<span class="bl">${fmt(save.best[r])}</span>` : ''}</i><b${placeName(r).length > 15 ? ' class="long"' : ''}>${placeName(r)}</b></${E}>`;
  };
  const panel = (t, i) => {
    const P = stops(i), n = built(t).length, pl = save.tours[t.id], cl = shut(t), b = before(t), on = o.now && o.now.cup && o.now.tour === t.id, go = !cl || fresh.includes(t) ? kind === 'tour' || all ? ready(t) ? `<button class="btn go ${on || !all && t === cur ? 'red' : ''}" data-t="${t.id}">${all ? n === 4 ? 'Whole tour' : 'Tour, ' + howMany(n) : pl ? 'Again' : 'Start'}</button>` : `<span class="tape more">More to come</span>` : '' : '';
    return `<div class="pan${on ? ' on' : ''}${!cl && kind === 'tour' && ready(t) ? ' tap' : ''}" data-p="${t.id}" style="left:${i * 25}%"><div class="rd" style="background-image:url(${img('tour_road')});background-position:${i / 3 * 100}% 0;${n && !fresh.includes(t) ? '' : 'opacity:0'}"></div>${t.rooms.map((r, k) => photo(t, r, k, P[k])).join('')}<h3 class="tape ttl">${t.name}</h3>${pl ? `<span class="rose r${Math.min(4, pl)}" style="background-image:url(${img('tour_rose')})">${pl < 9 ? nth(pl).replace(/(\D+)/, '<small>$1</small>') : '✓'}</span>` : ''}${go}
      ${i && cl ? `<div class="cov" style="background-image:url(${img('tour_cover')});background-position:${(i - 1) / 2 * 100}% 0"><h3 class="tape">${t.name}</h3><p>${!n ? 'Still being made' : b ? `Finish ${b.name}<br>and this one opens` : ''}</p><s class="tape"></s></div>` : ''}</div>`;
  };
  const el = ui.screen('tours', `<div class="col g6 mp"><div class="row g16"><button class="btn sm back" id="bk">Back</button><h2>${HEAD[kind]}</h2><span class="sp"></span>${kind === 'tour' || kind === 'one' ? `<span class="dark row g10"><span class="small">Drivers</span>${ui.seg('sk', [[0, 'Drowsy'], [1, 'Awake'], [2, 'Wide awake']], save.skill ?? 1)}</span>` : all ? '<span class="small">Everything is open when friends are over.</span>' : ''}</div><div class="fr"><div class="sheet" style="background-image:url(${img('tour_map')})">${TOURS.map(panel).join('')}</div></div></div>`, 'dim mid');
  ui.segOn('sk', v => { save.skill = +v; keep(); });
  const tour = id => { const t = TOURS.find(t => t.id === id); if (all) o.choose({ cup: true, tour: t.id, rooms: built(t) }); else ui.app.cup(t.id); };
  ui.on({ '#bk': () => o.back ? o.back() : ui.races(), '.go': (b, e) => { e.stopPropagation(); tour(b.dataset.t); }, '.pan.tap': p => { sfx('ui'); tour(p.dataset.p); }, 'button.ph': b => all ? o.choose({ cup: false, tour: undefined, rooms: [b.dataset.r] }) : kind === 'one' ? ui.app.single(b.dataset.r) : ui.app.free(b.dataset.r) });
  if (fresh.length || o.got) show(ui, el, fresh, o.got);
  return el;
}
// Right after a tour: the rosette is pinned on. Then the tape comes off the next cover, the paper folds up, the road is laid and the photos go down on it.
async function show(ui, el, L, got) {
  const live = () => el.isConnected; if (got && got.better) { const r = $(`[data-p=${got.t.id}] .rose`, el); if (r) { r.classList.add('pin'); setTimeout(() => live() && sfx('place'), 620); } await wait(1000); } else await wait(500);
  for (const t of L) {
    if (!live()) return; const p = $(`[data-p=${t.id}]`, el), c = $('.cov', p), ph = $$('.ph', p), go = $('.go', p); save.seen['map_' + t.id] = 1; keep(); if (!c) continue; for (const e of ph) e.classList.add('up'); go && go.classList.add('up'); p.classList.add('top');
    sfx('rip'); c.classList.add('peel'); await wait(420); if (!live()) return; sfx('paper'); c.classList.add('lift'); await wait(760); if (!live()) return; c.remove();
    const L2 = TOURS.indexOf(t) % 2 ? [...ph].reverse() : ph; lay(p, TOURS.indexOf(t), 1500); sfx('tape');
    for (const e of L2) { await wait(300); if (!live()) return; e.classList.remove('up'); e.classList.add('drop'); if (!e.classList.contains('none')) sfx('place', { v: .7 }); } await wait(420); if (!live()) return; go && go.classList.remove('up'); p.classList.remove('top'); if (ready(t)) p.classList.add('tap'), p.onclick = () => { sfx('ui'); ui.app.cup(t.id); };
  }
}
// the road picture, let through along the course a bit at a time
function lay(p, i, ms) {
  const rd = $('.rd', p), im = new Image(); im.src = img('tour_road'); const c = document.createElement('canvas'), d = Math.min(2, devicePixelRatio || 1), W = c.width = Math.round(p.clientWidth * d), H = c.height = Math.round(p.clientHeight * d), g = c.getContext('2d'); c.className = 'rd'; rd.after(c);
  const S = stops(i), Y = i % 2 ? 1 : -1, q = [[S[0][0] - .5, S[0][1] + Y * .06], [S[0][0] - .2, S[0][1] + Y * .1], ...S, [S[3][0] + .2, S[3][1] - Y * .1], [S[3][0] + .5, S[3][1] - Y * .06]], pts = []; for (let k = 1; k < q.length - 2; k++) for (let j = 0; j < 24; j++) { const t = j / 24, [a, b, e, f] = [q[k - 1], q[k], q[k + 1], q[k + 2]], h = m => .5 * (2 * b[m] + (e[m] - a[m]) * t + (2 * a[m] - 5 * b[m] + 4 * e[m] - f[m]) * t * t + (3 * b[m] - a[m] - 3 * e[m] + f[m]) * t ** 3); pts.push([h(0) * W, h(1) * H]); }
  const t0 = performance.now(), f = () => { if (!c.isConnected) return; const k = Math.min(1, (performance.now() - t0) / ms); g.globalCompositeOperation = 'source-over'; g.clearRect(0, 0, W, H); g.lineWidth = W * .4; g.lineJoin = 'round'; g.beginPath(); pts.slice(0, Math.max(2, Math.ceil(pts.length * k))).forEach((a, j) => j ? g.lineTo(...a) : g.moveTo(...a)); g.stroke(); g.globalCompositeOperation = 'source-in'; if (im.complete && im.naturalWidth) g.drawImage(im, im.naturalWidth * i / 4, 0, im.naturalWidth / 4, im.naturalHeight, 0, 0, W, H); if (k < 1) requestAnimationFrame(f); else { rd.style.transition = 'opacity .3s'; rd.style.opacity = 1; setTimeout(() => c.remove(), 400); } }; f();
}
