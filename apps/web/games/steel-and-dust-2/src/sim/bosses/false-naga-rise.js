import { FX_COLORS } from '../../art/fx-colors.js';
import { shake } from '../fx/camera-fx.js';
import { showBanner } from '../fx/effects.js';
import { PLACES, middleOf } from './false-naga-places.js';
import { circle, glide, poolOf, settleTo, sinkTo } from './false-naga-swim.js';
import { swellBefore, swellUp } from './false-naga-swell.js';
import { shownAt } from './false-naga-timeline.js';
import { gushAt, poolSplash } from './false-naga-water.js';
import { risenFor } from './rising.js';

// its entrance, written as its moves are: the long dark shape swims in, a dark post stands up out of its
// rings, it wakes and opens its hood, and only then is it named
const RISES = 158;
const WAKES = 184;
const STANDS = 206;
const NAMED = 232;
const FALLS_OFF = 14;
const ENTRANCE = {
  glides: { from: 60, until: 118, to: 'middle' },
  circles: { from: 119, until: 158, times: 1 },
  // the pool stands up over it, and runs off it as it comes through
  swells: { from: 134, until: 162, high: 0.34 },
  depth: [
    [0, 96],
    [RISES, 96],
    [RISES + 13, 38],
    [RISES + 23, 36],
    [STANDS - 2, 0],
  ],
};
const OPENS = NAMED - 4;
const DRAWN = [
  [0, 'rise', 0],
  [WAKES, 'rise', 1],
  [OPENS, 'rise', 2],
  [OPENS + 3, 'rise', 3],
  [OPENS + 6, 'rise', 4],
  [NAMED + 8, 'call', 1],
  [NAMED + 26, 'call', 2],
  [NAMED + 40, 'idle', 1],
  [NAMED + 50, 'idle', 0],
];
const SOUNDS = {
  [RISES + 4]: 'falseNagaRises',
  [WAKES]: 'falseNagaWakes',
  [OPENS]: 'falseNagaOpens',
};
// its first move comes from where it rose
const STAYS_FIRST = -90;
const NAME = { x: 104, y: 60, scale: 2, plate: 'waterPlate' };

function begin(game, boss) {
  const left = middleOf(game) - PLACES.middle;
  boss.x = left + 24;
  Object.assign(poolOf(boss), {
    stood: STAYS_FIRST,
    sunk: ENTRANCE.depth[0][1],
    trip: { from: boss.x, to: left + PLACES.right, heading: 1 },
  });
}

function swimIn(game, boss, time) {
  const { glides, circles } = ENTRANCE;
  if (time > glides.from && time <= glides.until) {
    glide(game, boss, ENTRANCE, time);
  } else if (time >= circles.from && time <= circles.until) {
    circle(game, boss, ENTRANCE, time);
  }
}

function comeThrough(game, boss, time) {
  const { from, until, high } = ENTRANCE.swells;
  if (time >= from && time <= until) {
    swellBefore(game, boss, ENTRANCE, time);
  } else if (time > until && time <= until + FALLS_OFF) {
    swellUp(game, boss, { x: boss.x, high: high * (1 - (time - until) / FALLS_OFF) });
  }

  if (time === until) {
    poolSplash(game, boss.x);
    gushAt(game, boss.x);
  }
}

function tellItsName(game, { def }) {
  showBanner(game, {
    text: def.name,
    sub: 'it holds the healing water',
    color: FX_COLORS.falseNagaLight,
    time: 60,
    place: NAME,
  });
  shake(game, 3, 16);
}

export function playFalseNagaRise(game, boss) {
  const time = risenFor(boss);
  if (time <= 1) {
    begin(game, boss);
  }

  swimIn(game, boss, time);
  if (time < STANDS) {
    sinkTo(game, boss, ENTRANCE, time);
  } else {
    settleTo(game, boss, 0);
  }

  comeThrough(game, boss, time);
  boss.facing = -1;
  if (time === RISES + 10) {
    shake(game, 2, 24);
  }

  if (SOUNDS[time]) {
    game.io.sfx(SOUNDS[time], false, { x: boss.x });
  }

  if (time === NAMED) {
    tellItsName(game, boss);
  }
}

export const falseNagaRisingFrame = (boss) => shownAt(DRAWN, risenFor(boss));

// its health bar waits for its name
export const isUnnamed = (boss) =>
  Boolean(boss.def.inPools) && boss.surfacing > 0 && risenFor(boss) < NAMED;
