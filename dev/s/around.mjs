// stand somewhere in ROOM and look: V="ex,ey,ez/ax,ay,az/fov;..." (default: from the middle, eight ways)
export default async ({ open, log }) => {
  const p = await open('Robin', { races: 2, seen: {} }); await p.scr('home'); await p.evaluate(() => __sh.freeze(true));
  for (const room of process.env.ROOM.split(',')) { await p.evaluate(r => __sh.app.free(r), room); for (let i = 0; i < 100 && await p.evaluate(() => { const S = __sh.sess; if (S && __sh.app.match.sess) __sh.step(.001); return __sh.app.match.phase === 'load'; }); i++) await p.waitForTimeout(300);
    const V = process.env.V ? process.env.V.split(';').map(q => q.split('/').map(v => v.split(',').map(Number))) : Array.from({ length: 8 }, (_, i) => { const a = i * Math.PI / 4; return [[0, 26, 0], [Math.cos(a) * 60, 6, -Math.sin(a) * 60], [70]]; });
    await p.evaluate(() => { document.getElementById('ui').style.visibility = 'hidden'; }); for (let i = 0; i < V.length; i++) { await p.evaluate(([e, a, f]) => { const S = __sh.sess; S.shot = (dt, C, K) => { C.position.set(...e); C.up.set(0, 1, 0); C.lookAt(...a); C.fov = f ? f[0] : 60; C.updateProjectionMatrix(); C.updateMatrixWorld(); K.foc = 60; }; S.phase = 'race'; __sh.step(.02, 1); }, V[i]); await p.shot(room + String(i).padStart(2, '0')); } }
};
