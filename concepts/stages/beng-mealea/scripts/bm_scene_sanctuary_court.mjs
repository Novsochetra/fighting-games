// where every picture of the court's play plane stands on its screen, as the game itself places them, and the
// walk line of its ground: bm_scene_sanctuary_relit.py lays the lamps' light on them. From the worktree root:
//   node concepts/stages/beng-mealea/scripts/bm_scene_sanctuary_court.mjs
import { pathToFileURL } from 'node:url';

const root = pathToFileURL(`${process.cwd()}/apps/web/games/steel-and-dust-2/`);
const load = (file) => import(new URL(file, root));
const { MISSIONS } = await load('src/data/missions/index.js');
const { groundAt, floorBelow } = await load('src/sim/stage/terrain.js');
const { BENG_MEALEA } = await load('src/data/missions/specs/24-beng-mealea.js');
const { SANCTUARY_PIECES } = await load('src/data/backdrops/beng-mealea-sanctuary-pieces.js');

const { terrain, zones } = MISSIONS.find(({ theme }) => theme === 'bengMealea');
const { left } = zones.at(-1);
const court = BENG_MEALEA.zones.at(-1);

const dress = court.dress.map(([at, name, ...rest]) => {
  const raise = rest.find(Number.isFinite) ?? 0;
  const floor = rest.includes('top')
    ? floorBelow(terrain, left + at, -Infinity)
    : groundAt(terrain, left + at);
  const piece = SANCTUARY_PIECES.dress[name] ?? {};
  const isBehind = rest.includes('behind') || Boolean(piece.behind);

  return { name, at, foot: floor - raise + (piece.sink ?? 0), behind: isBehind };
});
const decks = court.platforms.map(({ at, width, top, kind }) => {
  const { file, walk } = SANCTUARY_PIECES.decks[kind];

  return { name: file, at: at + width / 2, walk: 184 - top - walk };
});
const ground = Array.from({ length: 384 }, (_, x) => Math.round(groundAt(terrain, left + x)));
console.log(JSON.stringify({ dress, decks, ground, lamps: court.lamps, gate: court.gateLamp }));
