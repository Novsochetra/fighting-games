import { AP_COLORS } from '../../art/ap-colors.js';
import { AP_HEIGHT, AP_KINDLE } from '../../data/ap.js';
import { activeEnd } from '../../data/moves/define-move.js';
import { clamp } from '../../lib/math.js';
import { arenaBounds } from '../fighters/arena-bounds.js';
import { shake } from '../fx/camera-fx.js';
import { fxBetween } from '../fx/fx-random.js';
import { addSparks } from '../fx/particles.js';
import { floorBelow } from '../stage/terrain.js';
import { flyAt, holdStill } from './ap-flight.js';
import { preyOf } from './ap-prey.js';
import { cutRibbon } from './ap-ribbon.js';
import { loose } from './ap-shot.js';
import { thicketNear } from './ap-thorns.js';
import { appearFacing } from './ap-turning.js';

const FIREFLIES = 12;
const CLEAR_OF_THORNS = 18;
// two times behind her prey, then once in the way they are going
const AHEAD_EVERY = 3;

export function scatterFireflies(game, { x, y }, count = FIREFLIES) {
  for (let i = 0; i < count; i++) {
    const angle = (i / count) * Math.PI * 2;
    const speed = fxBetween(game, 1.4, 2.8);
    game.particles.push({
      kind: 'firefly',
      x: x + Math.cos(angle) * 6,
      y: y + Math.sin(angle) * 6,
      vx: Math.cos(angle) * speed,
      vy: Math.sin(angle) * speed * 0.7,
      phase: fxBetween(game, 0, Math.PI * 2),
      life: 100,
      maxLife: 100,
      color: AP_COLORS.firefly,
      halo: AP_COLORS.fireflyHalo,
    });
  }
}

function clearOfThorns(game, x, away) {
  const fence = thicketNear(game, x, CLEAR_OF_THORNS);

  return fence ? fence.x + away * CLEAR_OF_THORNS : x;
}

function kindlingSpot(game, boss) {
  const prey = preyOf(game, boss);
  boss.ai.kindled = (boss.ai.kindled ?? 0) + 1;
  const isAhead = boss.ai.kindled % AHEAD_EVERY === 0;
  const side = isAhead ? prey.facing : -prey.facing;
  const gap = isAhead ? AP_KINDLE.ahead : AP_KINDLE.behind;
  const { min, max } = arenaBounds(game, boss);
  const x = clamp(clearOfThorns(game, prey.x + side * gap, side), min, max);

  return { x, y: floorBelow(game.terrain, x, prey.y - 8) };
}

function goOut(game, boss) {
  addSparks(game, { x: boss.x, y: boss.y, count: 8, color: AP_COLORS.deep, speed: 1.4 });
  const spot = kindlingSpot(game, boss);
  holdStill(boss);
  Object.assign(boss, { x: spot.x, y: spot.y - AP_HEIGHT.open });
  cutRibbon(boss);

  loose(game, boss, { kind: 'apRing', ...spot });
  scatterFireflies(game, { x: spot.x, y: spot.y - 26 });
  game.io.sfx('apOut', false, { x: spot.x });
}

function kindle(game, boss) {
  const { x } = boss;
  const y = boss.y + AP_HEIGHT.open;
  loose(game, boss, { kind: 'apFlare', x, y, damage: AP_KINDLE.damage });
  shake(game, 3, 10);
  game.io.sfx('apKindle', false, { x });
  appearFacing(game, boss);
  flyAt(boss, AP_HEIGHT.open);
}

export function playKindle(game, boss, move, time) {
  if (time === 0) {
    flyAt(boss, AP_HEIGHT.open);
    game.io.sfx('apDim', false, { x: boss.x });
  }

  if (time === move.startup) {
    goOut(game, boss);
  } else if (time === activeEnd(move)) {
    kindle(game, boss);
  }
}
