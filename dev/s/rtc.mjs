// how often the direct line between two players is made: once, and it stays
export default async ({ open, log }) => {
  const before = c => c.addInitScript(() => { const R = window.RTCPeerConnection; window.NPC = []; window.RTCPeerConnection = function (...a) { NPC.push(Math.round(performance.now() / 100) / 10); return new R(...a); }; });
  const A = await open('Ada', {}, '', { before }); await A.scr('home'); await A.click('#mNet'); await A.click('#mk'); await A.scr('lob'); const url = await A.evaluate(() => __sh.net.link()), B = await open('Bo', {}, url.slice(url.indexOf('#')), { before }); await B.scr('lob'); for (const p of [A, B]) await p.evaluate(() => __sh.freeze(true));
  for (let i = 0; i < 5; i++) { await A.waitForTimeout(6000); for (const p of [A, B]) log(p.nm, await p.evaluate(() => [performance.now() / 1000 | 0, 'made', NPC.join(' '), 'direct', [...__sh.net.peers.values()].map(p => !!(p.ev && p.ev.readyState === 'open')).join()].join(' '))); }
};
