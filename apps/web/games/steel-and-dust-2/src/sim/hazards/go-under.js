import { heroNear } from '../coop/heroes.js';
import { missionOf } from '../stage/mission.js';
import { comesUpLate, reedShape } from './reeds.js';
import { waterRowAt } from './water-spots.js';

// a road may have reeds of its own (`reedLook`), each spot always the same one of them
function reedAt(game, x, spots) {
  const mission = missionOf(game);
  const late = comesUpLate(mission, { ambush: 'surface', spots }, x);

  return mission.reedLook ? { look: mission.reedLook, shape: reedShape(mission, x), late } : {};
}

export function goUnder(game, x, { kind, spots = null, ...more }) {
  game.projectiles.push({
    kind: 'lurker',
    raiderKind: kind,
    x,
    y: waterRowAt(game.terrain, x),
    direction: heroNear(game, x).x >= x ? 1 : -1,
    speed: 0,
    side: 'enemy',
    time: 0,
    rise: null,
    raider: null,
    ...more,
    ...reedAt(game, x, spots),
    hitTargets: new Set(),
  });
}
