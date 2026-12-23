import { AP_END, AP_HEIGHT } from '../../data/ap.js';
import { clamp, smoothstep } from '../../lib/math.js';
import { dropLoot } from '../items/loot-drops.js';
import { groundAt } from '../stage/terrain.js';
import { missionOf } from '../stage/mission.js';
import { scatterFireflies } from './ap-kindle.js';
import { flyAt, holdStill } from './ap-flight.js';
import { cutRibbon } from './ap-ribbon.js';

const IN_DOORWAY = 0.4;
const SWAYS = { wide: 5, turns: 3 };
const FIREFLIES = { every: 22, count: 5, over: 44 };

// the lamp over the way out, or the doorway itself on a road without one
function lampAt(game) {
  const lamp = (game.lamps ?? []).find(({ place }) => place === 'gate');
  if (lamp) {
    return { x: lamp.x, y: lamp.y };
  }

  const { left, right, opening } = missionOf(game).wayOut.doorway;

  return { x: (left + right) / 2, y: opening.y + opening.height * IN_DOORWAY };
}

function goTo(boss, phase, own = {}) {
  Object.assign(boss.yielding, { phase, time: 0, ...own });
}

function bow(game, boss, { time }) {
  const { height, ticks } = AP_END.clears;
  const low = Math.min(AP_HEIGHT.open, groundAt(game.terrain, boss.x) - AP_END.under);
  const lifted = smoothstep((time - ticks[0]) / (ticks[1] - ticks[0]));
  flyAt(boss, low + Math.max(0, height - low) * lifted);
  if (time >= AP_END.still) {
    holdStill(boss);
    game.io.sfx('apTurnsWarm', false, { x: boss.x });
    goTo(boss, 'shrink');
  }
}

function shrink(game, boss, { time }) {
  if (time < AP_END.shrink) {
    return;
  }

  cutRibbon(boss);
  const to = lampAt(game);
  const from = { x: boss.x, y: boss.y };
  const way = Math.hypot(to.x - from.x, to.y - from.y);
  goTo(boss, 'drift', { from, to, length: clamp(way / AP_END.pace, ...AP_END.drift) });
  dropLoot(game, boss);
}

// the fireflies come back as the bead goes by
function callFireflies(game, boss, time) {
  if (time % FIREFLIES.every === 0) {
    const y = groundAt(game.terrain, boss.x) - FIREFLIES.over;
    scatterFireflies(game, { x: boss.x, y }, FIREFLIES.count);
  }
}

function drift(game, boss, { time, from, to, length }) {
  const share = smoothstep(time / length);
  const arc = Math.sin(share * Math.PI);
  boss.x = from.x + (to.x - from.x) * share;
  boss.y =
    from.y +
    (to.y - from.y) * share -
    arc * AP_END.rise +
    Math.sin(share * Math.PI * 2 * SWAYS.turns) * SWAYS.wide * arc;
  callFireflies(game, boss, time);

  if (time >= length) {
    game.io.sfx('apLamp', false, { x: to.x });
    goTo(boss, 'rest');
  }
}

const PHASES = { bow, shrink, drift, rest: () => {} };

// beaten, she is not struck down: she stops, her light shrinks to one small warm bead, and it drifts
// to the lamp over the way out and lights it. Her chest is left where she hung, once she is gone
export function endOfAp(game, boss) {
  const { yielding } = boss;
  yielding.time++;
  // her strip runs on through the phases (ap-drift.js)
  yielding.since = (yielding.since ?? 0) + 1;
  PHASES[yielding.phase](game, boss, yielding);
}
