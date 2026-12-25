// four cars in the garage, from the front and turned: CARS=sleeper,flurry,...
export default async ({ open }) => {
  const K = (process.env.CARS || 'sleeper,flurry,bucket,ahoy').split(','), p = await open('Old', { cars: ['captain', ...K], races: 9, seen: { tours: 1 } });
  await p.scr('home'); await p.evaluate(() => __sh.ui.garage()); await p.waitForTimeout(500);
  for (const c of K) { await p.click(`[data-c=${c}]`); await p.st(.05, 3); await p.shot(c); await p.mouse.move(500, 250); await p.mouse.down(); for (let i = 1; i <= 6; i++) await p.mouse.move(500 + i * 45, 250); await p.mouse.up(); await p.st(.05, 3); await p.shot(c + '_b'); }
};
