// the street at night, up to the end. PART=stops,scenes,all, and FILM=name (dev/scenes.mjs). ALL=1: everybody comes
import { kit } from '../scenes.mjs';
export default async t => {
  const { log } = t, { E, p, ok, go, run, film, scenes, end } = await kit(t, 'night', 'folk'), parts = (E.PART || 'stops').split(','); if (E.FILM) return film();
  if (parts.includes('stops')) for (const at of [0, 1, 2, 3, 4, 5, 6]) { await go(at); const s = await run(60); ok([0, 3, 4, 5].includes(at) ? s.mode === 'scene' : s.mode === 'roam' && s.k === at, `start at ${at}: ${JSON.stringify(s)}`); }
  if (parts.includes('scenes')) await scenes([[0, 'off', '', 1], [1, 'met', 'M.put(me,P(334,150,6,3.1))', 2], [2, 'late', "M.scene(A.late(M),'late')", 3, 'scene'], [3, 'both', '', 4, 'scene'], [4, 'all', '', 5, 'scene']]);
  end();
};
