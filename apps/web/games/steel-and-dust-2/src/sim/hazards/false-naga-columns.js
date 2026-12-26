import { landingRow } from '../bosses/false-naga-bank.js';
import { pavingOf } from '../bosses/false-naga-places.js';
import { shake } from '../fx/camera-fx.js';
import { SLOTS, isDry, litFloors, stretchesIn } from './false-naga-dry.js';

const DAMAGE = 9;
const AFTER_EACH = 3;
// the stones boil this long before the water stands up there
export const COLUMN_TELL = 32;
const STANDS = [5, 24];
const COLUMN_TICKS = 36;
const COLUMN_HIT = { knockback: [1.6, -4.4], knockdown: true, hitstop: 7, hitstun: 22 };
// this close to where it stands the water stands up behind it
const BESIDE = 44;
// the water comes up in the holes this long after its blades are down
const LATE = 6;

export const roundAt = ({ columns }, time) =>
  columns ? columns.beats.indexOf(time + COLUMN_TELL) : -1;

const LAST_ORDER = (SLOTS - 1) * AFTER_EACH;

export function dryFloors(game, { beats }, time) {
  const over = beats.map((beat) => beat + STANDS[1] + LAST_ORDER);

  return litFloors(game, { first: beats[0] - COLUMN_TELL, over }, time);
}

const orderOf = (slot, round, rounds) => (round === rounds - 1 ? SLOTS - 1 - slot : slot);

const column = (boss, { x, y, direction, time }) => ({
  kind: 'falseNagaColumn',
  x,
  y,
  direction,
  time,
  behind: Math.abs(x - boss.x) < BESIDE,
  speed: 0,
  side: boss.side,
  damage: DAMAGE,
  hitTargets: new Set(),
});

// once the slabs are gone its tail drives the pool up through the holes they left, one at each end of
// the paving, so that there is no jumping its wave there
export const spoutsAt = ({ slaps }, time) => Boolean(slaps) && time === slaps - COLUMN_TELL + LATE;

export function markSpouts(game, boss) {
  const { row } = pavingOf(game);
  for (const x of boss.pool.sockets ?? []) {
    const direction = x < boss.x ? 1 : -1;
    game.projectiles.push(column(boss, { x, y: row, direction, time: -COLUMN_TELL }));
  }
}

export function markColumns(game, boss, { columns }, round) {
  const { paving, bank, step } = stretchesIn(game);
  for (const { slot, left, right } of [...paving, ...bank, step]) {
    if (!isDry(slot, round)) {
      const x = (left + right) / 2;
      const direction = slot % 2 ? 1 : -1;
      const time = -COLUMN_TELL - orderOf(slot, round, columns.beats.length) * AFTER_EACH;
      game.projectiles.push(column(boss, { x, y: landingRow(game, x), direction, time }));
    }
  }
}

export function standColumn(game, { x, time }) {
  if (time === 0) {
    shake(game, 1, 6);
    game.io.sfx('splash', false, { x, vol: 0.6 });
  }
}

export const COLUMN_RULES = {
  falseNagaColumn: {
    range: COLUMN_TICKS,
    area: ({ x, y }) => ({ x: x - 10, y: y - 50, width: 20, height: 50 }),
    hit: COLUMN_HIT,
    enemyWeapon: 'none',
    armed: ({ time }) => time >= STANDS[0] && time < STANDS[1],
  },
};
