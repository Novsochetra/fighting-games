import { findLast } from '../../lib/lists.js';
import { missionOf } from '../stage/mission.js';
import { hurtBox } from './boxes.js';

// ticks after a man's last blow, and after the first of the row, in which one more is added to his number
const TAKES = { next: 24, whole: 90 };
// how long a number that has grown hangs again: from the tick it has risen
const RISEN = 14;
// a number stands this far off his side, clear of the bar over his head, and starts this far under his crown
const BESIDE = 14;
const UNDER_CROWN = 2;
// flung further than this from his number, he starts another
const LEAVES_IT = 60;

const takesMore = (row, { target }, tick) =>
  tick - row.last < TAKES.next &&
  tick - row.since < TAKES.whole &&
  Math.abs(row.x - target.x) < LEAVES_IT;

function grow(row, { damage, color, size, tick }) {
  row.last = tick;
  row.sum += damage;
  row.text = String(Math.round(row.sum));
  row.time = Math.min(row.time, RISEN);
  if (damage > row.heaviest) {
    Object.assign(row, { heaviest: damage, color, size });
  }
}

function besideHim({ target, x, y }, direction) {
  const body = hurtBox(target);
  if (!body) {
    return { x, y };
  }

  const edge = direction < 0 ? body.x : body.x + body.width;

  return { x: edge + direction * BESIDE, y: body.y + UNDER_CROWN };
}

// blow after blow on one man are one number, that hangs by his side and grows: five of them on his chest hid him
// and could not be read
export function addToRow(game, hit, { direction, ...blow }) {
  const tick = game.tickCount;
  const row = findLast(game.floaters, ({ of }) => of === hit.target);
  if (row && takesMore(row, hit, tick)) {
    grow(row, { ...blow, tick });
    return;
  }

  const { damage, color, size } = blow;
  game.floaters.push({
    ...{ of: hit.target, since: tick, last: tick, sum: damage, heaviest: damage },
    ...{ text: String(Math.round(damage)), color, size, time: 0, vx: direction * 0.25 },
    ...besideHim(hit, direction),
  });
}

export const isGathered = (game) => Boolean(game.stage && missionOf(game).gathersBlows);
