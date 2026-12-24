// the garage goes online under a code right after the first race, and another device picks it up
export default async ({ open, log }) => {
  const A = await open('Ada', {}); await A.scr('home'); const t = Date.now(); await A.evaluate(() => { __sh.freeze(true); __sh.save.best.living = 40; __sh.save.races = 1; __sh.save.cars.push('zip'); __sh.ui.settings(() => { }); document.querySelector('#nm').onchange(); });
  for (let i = 0; i < 60; i++) { if (await A.evaluate(() => __sh.cloud.code() && __sh.cloud.status.state === 'saved' && !__sh.cloud.status.unsaved)) break; await A.waitForTimeout(500); } log('after', Date.now() - t, 'ms', await A.evaluate(() => JSON.stringify(__sh.cloud.status))); await A.shot('garA');
  const code = await A.evaluate(() => __sh.cloud.code()), B = await open('Bo', {}); await B.scr('home'); await B.evaluate(c => __sh.cloud.link(c), code); await B.waitForTimeout(500); log('second device', await B.evaluate(() => JSON.stringify([__sh.save.cars, __sh.save.best, __sh.save.name])));
};
