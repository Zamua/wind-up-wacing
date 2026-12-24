// lobby, race, lobby, race: the title picture comes back behind the lobby and is gone in every race, also when the race starts while it is still loading
export default async ({ open, log }) => {
  const A = await open('Ada', {}); await A.scr('home'); await A.click('#mNet'); await A.click('#mk'); await A.scr('lob');
  await A.evaluate(() => { __sh.freeze(true); setInterval(() => { const S = __sh.sess; if (S && !S.qd) { S.qd = 1; S.draw = () => { }; } __sh.step(.03); }, 30); const M = __sh.app.match; M.cast(['set', { ...M.set, rooms: ['bathroom', 'kitchen'] }]); });
  const st = () => A.evaluate(() => `${__sh.app.match.phase} title picture ${!!__sh.attract} rooms ${__sh.core.scene.children.filter(o => o.children.length > 20).length} ${__sh.sess ? __sh.sess.room : ''}`), until = async f => { for (let i = 0; i < 80; i++) { if (await A.evaluate(f)) return; await A.waitForTimeout(250); } log('too long', String(f), await st()); }, race = () => __sh.app.match.phase === 'race' && __sh.app.match.sess;
  await A.evaluate(() => __sh.app.match.start()); await until(race); await A.waitForTimeout(3000); log('started at once:', await st());
  await A.evaluate(() => __sh.app.match.cast(['lobby'])); await until(() => __sh.attract); await A.waitForTimeout(500); log('back in the lobby:', await st());
  await A.evaluate(() => __sh.app.match.start()); await until(race); await A.waitForTimeout(3000); log('second start:', await st());
};
