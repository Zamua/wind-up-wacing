// the second place south of the park. PART=stops,scenes, and FILM=name (dev/scenes.mjs)
import { kit } from '../scenes.mjs';
export default async t => {
  const { E, ok, go, run, film, scenes, end } = await kit(t, 'town', 'cat'), parts = (E.PART || 'stops,scenes').split(','); if (E.FILM) return film();
  if (parts.includes('stops')) for (const at of [0, 1, 2, 3, 4]) { await go(at); const s = await run(30); ok(s.mode === 'roam' && s.k === at, `start at ${at}: ${JSON.stringify(s)}`); }
  if (parts.includes('scenes')) await scenes([[0, 'dark', 'M.put(me,P(0,-60,0,-1.57))', 1], [1, 'won', "M.stage=1;M.scene(M.wonScene(),'won')", 2], [2, 'wake', 'M.put(me,P(0,-141,0,1.57))', 3], [3, 'fits', 'M.put(me,P(-172,-340,0,3.14))', 4], [4, 'stroke', "M.scene(A.stroke(M),'stroke')", 4]]);
  end();
};
