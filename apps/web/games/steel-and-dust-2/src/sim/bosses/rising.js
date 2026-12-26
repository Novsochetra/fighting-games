import { shake } from '../fx/camera-fx.js';
import { floodSplash } from '../fx/flood-fx.js';

// the ticks into his rise the water heaves over him, his crown breaks it and his shoulders throw
// it off to both sides
const HEAVES = [4, 20];
const BREAKS = 30;
const SHRUGS = [
  [52, -30],
  [58, 26],
  [78, 0],
];

export const risenFor = ({ def, surfacing }) => def.surfaces.ticks - surfacing;

export function playRise(game, boss) {
  const time = risenFor(boss);
  boss.dripping = 170;
  if (HEAVES.includes(time)) {
    shake(game, 2, 14);
    game.io.sfx('tide', false, { x: boss.x, vol: 0.6 });
  }

  if (time === BREAKS) {
    floodSplash(game, boss);
    shake(game, 4, 30);
  }

  for (const [at, gap] of SHRUGS) {
    if (time === at) {
      floodSplash(game, { x: boss.x + gap, y: boss.y }, { vol: 0.5 });
    }
  }
}
