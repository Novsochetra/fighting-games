import { BOSS_ULT_COLORS } from '../../art/boss-colors.js';
import { arenaBounds } from '../fighters/arena-bounds.js';
import { bodyPoint, bodySize } from '../fighters/body-point.js';
import { floorUnder } from '../fighters/terrain-motion.js';
import { shake } from '../fx/camera-fx.js';
import { addFloatText } from '../fx/effects.js';
import { addDust } from '../fx/particles.js';
import { markPounce } from '../hazards/pounce-mark.js';
import { floorBelow } from '../stage/terrain.js';
import { addBurst } from '../summons/bursts.js';
import { heroNear } from '../coop/heroes.js';

function warnOfRoar(game, boss, move) {
  const hero = heroNear(game, boss.x);
  const color = BOSS_ULT_COLORS[boss.kind].title;
  addFloatText(game, { x: hero.x, y: hero.y - 48, text: move.roar.text ?? 'Jump!', color });
}

// the rings come out of its open jaws (`mouth`, in its own units, body-point.js)
function roarRing(game, boss, move, time) {
  const { mouth, ringLook } = boss.def;
  addBurst(game, { sprite: ringLook, ...bodyPoint(boss, mouth), scale: bodySize(boss, 1) });
  if (time === move.roar.rings[0]) {
    game.io.sfx('roar', false, { x: boss.x });
  }
}

// one waiting overhead (a lion on its lintel) drops onto the spot under the hero, marked as it
// gathers itself and kept till it lands there
function markDive(game, boss, move) {
  const bounds = arenaBounds(game, boss);
  const x = Math.min(bounds.max, Math.max(bounds.min, heroNear(game, boss.x).x));
  const y = floorBelow(game.terrain, x, -Infinity);
  boss.ai.dive = { to: { x, y }, from: { x: boss.x, y: boss.y } };
  boss.facing = Math.sign(x - boss.x) || boss.facing;

  markPounce(game, { x, y, side: boss.side, life: move.startup - move.skyDive.markAt });
}

function diveDown(game, boss, move, time) {
  const { from, to } = boss.ai.dive;
  const share = (time + 1 - move.skyDive.at) / (move.startup - move.skyDive.at);
  const fall = share * share;
  Object.assign(boss, {
    x: from.x + (to.x - from.x) * share,
    y: Math.min(to.y - 0.1, from.y + (to.y - from.y) * fall),
    vx: 0,
    vy: share >= 1 ? 1 : 0,
    airborne: true,
  });

  if (time === move.skyDive.at) {
    game.io.sfx('swingAxeBig', false, { x: boss.x });
  }
}

export function landHeavily(game, boss) {
  addDust(game, { x: boss.x, y: floorUnder(game.terrain, boss), count: 14 });
  shake(game, 5, 14);
  game.io.sfx('heavy', false, { x: boss.x });
}

const during = (span, time) => Boolean(span) && time >= span[0] && time < span[1];

// the beats of a beast that roars, and drops on a hero from over his head, read with the other
// bosses' in move-cues.js
export const BEAST_CUES = [
  [(move, time) => time === move.roar?.warnAt, warnOfRoar],
  [(move, time) => Boolean(move.roar?.rings?.includes(time)), roarRing],
  [(move, time) => time === move.skyDive?.markAt, markDive],
  [(move, time) => during(move.skyDive && [move.skyDive.at, move.startup], time), diveDown],
  [(move, time) => Boolean(move.landing) && time === move.startup, landHeavily],
];
