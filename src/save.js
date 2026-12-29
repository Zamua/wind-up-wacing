// What the game remembers on this device.
const K = 'smallhours.v1'; const def = () => ({ cars: ['captain'], car: 'captain', best: {}, ghosts: {}, keys: [], open: [], tours: {}, cups: 0, races: 0, tale: 0, taleAt: 0, name: '', vol: .8, mus: .7, q: '', cam: 0, seen: {}, feel: 'mid', gas: '', id: Math.random().toString(36).slice(2, 10) });
export const save = def(); try { Object.assign(save, JSON.parse(localStorage.getItem(K) || '{}')); } catch { }
// on a touch screen the gas works by itself, unless the player chose to do it with a thumb
delete save.autoGas; export const autoGas = () => save.gas !== 'thumb';
// a course that has changed: a ghost recorded on the old one would drive through the furniture
if (!(save.fix >= 1)) { save.fix = 1; delete save.ghosts.laundromat; }
const subs = []; export const onKeep = f => subs.push(f);
export const keep = () => { for (const f of subs) f(); try { localStorage.setItem(K, JSON.stringify(save)); } catch { try { localStorage.setItem(K, JSON.stringify({ ...save, ghosts: {} })); } catch { } } };
export const INAPP = () => !(document.fullscreenElement || document.webkitFullscreenElement) && (navigator.standalone === true || matchMedia('(display-mode: standalone)').matches || matchMedia('(display-mode: fullscreen)').matches);
const N1 = ['Quiet', 'Sleepy', 'Wobbly', 'Brave', 'Tiny', 'Rapid', 'Sneaky', 'Midnight', 'Lucky', 'Rusty'], N2 = ['Biscuit', 'Button', 'Sprocket', 'Thimble', 'Marble', 'Domino', 'Teacup', 'Slipper', 'Pickle', 'Acorn'];
export const nick = () => { const r = n => Math.floor(Math.random() * n); return N1[r(10)] + ' ' + N2[r(10)]; };
if (!save.name) save.name = nick();
