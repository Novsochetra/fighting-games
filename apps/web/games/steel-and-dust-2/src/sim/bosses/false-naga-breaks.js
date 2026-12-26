import { FX_COLORS } from '../../art/fx-colors.js';
import { shake } from '../fx/camera-fx.js';
import { addSparks } from '../fx/particles.js';
import { addBurst } from '../summons/bursts.js';
import { pointOn } from './false-naga-points.js';
import { steamAt } from './false-naga-vents.js';

// spots on it as each blow leaves it: flung back, or its head hanging (false-naga-end-frames.js)
const THROAT = { ahead: -20, up: 64 };
const BELLY = { ahead: 5, up: 27 };
const HOOD = { ahead: -24, up: 80 };
const NAPE = { ahead: -18, up: 42 };
const BREAKS_OF_NECK = new Set([THROAT, NAPE]);
// its plates fly out of the fire they went off in
const PLATES_AFTER = 5;
// what bursts on it after its last blow, one plate after another and then two at once, as [tick, how]
export const BREAKS = [
  [1, { spots: [THROAT], shakes: 5 }],
  [12, { spots: [HOOD], shakes: 3 }],
  [26, { spots: [BELLY], shakes: 3 }],
  [34, { spots: [NAPE], shakes: 3 }],
  [46, { spots: [THROAT, BELLY], shakes: 7, isLast: true }],
];

// no two one after the other go off, or fly apart, the same way
function burst(game, boss, { sprite, spot }) {
  const at = pointOn(boss, spot);
  const direction = boss.facing * (BREAKS_OF_NECK.has(spot) ? 1 : -1);
  addBurst(game, { sprite, ...at, scale: 1, direction });

  return at;
}

function breakAt(game, boss, { spots, shakes, isLast }) {
  for (const spot of spots) {
    const sprite = isLast ? 'falseNagaFire' : 'falseNagaFlash';
    const at = burst(game, boss, { sprite, spot });
    addSparks(game, { ...at, count: 8, color: FX_COLORS.falseNagaSpark, speed: 3.4 });
  }

  shake(game, shakes, isLast ? 22 : 9);
  game.io.sfx('falseNagaJolts', false, { x: boss.x });
  if (isLast) {
    steamAt(game, pointOn(boss, HOOD), -boss.facing, 'back');
    game.io.sfx('falseNagaVentsBlow', false, { x: boss.x });
  }
}

export function breakUp(game, boss, time) {
  const goesOff = BREAKS.find(([tick]) => tick === time);
  if (goesOff) {
    breakAt(game, boss, goesOff[1]);
  }

  const fliesApart = BREAKS.find(([tick]) => tick + PLATES_AFTER === time);
  fliesApart?.[1].spots.forEach((spot) => burst(game, boss, { sprite: 'falseNagaBurst', spot }));
}
