import { landingRow } from '../bosses/false-naga-bank.js';
import { pavingOf } from '../bosses/false-naga-places.js';
import { falseNagaPoint } from '../bosses/false-naga-points.js';
import { steamAt } from '../bosses/false-naga-vents.js';
import { shake } from '../fx/camera-fx.js';
import { addBurst } from '../summons/bursts.js';
import { landings } from './false-naga-spots.js';

const DAMAGE = 10;
const HIGH = [12, 20, 30];
export const SHOT_FLIES = 24;
const SHOT_STRIKES = 5;
const PUDDLE_LASTS = 46;
const BURST_SCALE = 1;
const SHOT_HIT = { knockback: [2.2, -2.8], knockdown: true, hitstop: 6, hitstun: 20 };

export function markShots(game, boss, { bolts }) {
  const { at, marksAt, every, count } = bolts;
  landings(game, boss, count).forEach((x, i) => {
    const y = landingRow(game, x);
    game.projectiles.push({
      kind: 'falseNagaShot',
      x,
      y,
      isOnSlab: y < pavingOf(game).row,
      from: falseNagaPoint(boss, 'spits'),
      high: HIGH[i],
      direction: boss.facing,
      speed: 0,
      side: boss.side,
      time: marksAt - at - i * every,
      damage: DAMAGE,
      hitTargets: new Set(),
    });
  });
}

const shotLeavesAt = ({ at, every, count }, time) =>
  time >= at && (time - at) % every === 0 && time < at + every * count;

export const shotsLeaveAt = ({ bolts }, time) => Boolean(bolts) && shotLeavesAt(bolts, time);

export function spit(game, boss) {
  const at = falseNagaPoint(boss, 'spits');
  steamAt(game, at, boss.facing);
  shake(game, 1, 5);
  game.io.sfx('falseNagaSpits', false, { x: at.x });
}

export function shotAt({ from, x, y, high, time }) {
  const share = Math.min(1, time / SHOT_FLIES);

  return {
    x: Math.round(from.x + (x - from.x) * share),
    y: Math.round(from.y + (y - 6 - from.y) * share * share - 4 * high * share * (1 - share)),
  };
}

export function flyShot(game, { x, y, from, time }) {
  if (time === SHOT_FLIES) {
    const direction = x < from.x ? -1 : 1;
    addBurst(game, { sprite: 'falseNagaShotBurst', x, y: y + 1, scale: BURST_SCALE, direction });
    game.io.sfx('falseNagaBursts', false, { x });
  }
}

export const SHOT_RULES = {
  falseNagaShot: {
    range: SHOT_FLIES + PUDDLE_LASTS,
    area: ({ x, y }) => ({ x: x - 13, y: y - 24, width: 26, height: 24 }),
    hit: SHOT_HIT,
    enemyWeapon: 'none',
    armed: ({ time }) => time >= SHOT_FLIES && time < SHOT_FLIES + SHOT_STRIKES,
  },
};
