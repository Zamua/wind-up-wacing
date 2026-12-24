// how high is the ground: ROOM, X="a,b,step" Z="a,b,step" Y=from where it looks down
export default async ({ open, log }) => {
  const p = await open('Robin', { races: 2, seen: {} }); await p.scr('home'); await p.evaluate(() => __sh.freeze(true)); await p.evaluate(r => __sh.app.free(r), process.env.ROOM); for (let i = 0; i < 100 && await p.evaluate(() => { const S = __sh.sess; if (S && __sh.app.match.sess) __sh.step(.001); return __sh.app.match.phase === 'load'; }); i++) await p.waitForTimeout(300);
  const g = s => s.split(',').map(Number), X = g(process.env.X), Z = g(process.env.Z), Y = +(process.env.Y || 40); const R = await p.evaluate(([X, Z, Y]) => { const w = __sh.sess.w, out = []; for (let z = Z[0]; z <= Z[1]; z += Z[2]) { const r = []; for (let x = X[0]; x <= X[1]; x += X[2]) { const h = __sh.Tale.under(w, x, Y, z, Y + 30); r.push(h == null ? '  --' : h.toFixed(1).padStart(5)); } out.push(String(z).padStart(5) + ' | ' + r.join(' ')); } return out; }, [X, Z, Y]);
  const h = []; for (let x = X[0]; x <= X[1]; x += X[2]) h.push(String(x).padStart(5)); console.log('      | ' + h.join(' ')); for (const r of R) console.log(r);
};
