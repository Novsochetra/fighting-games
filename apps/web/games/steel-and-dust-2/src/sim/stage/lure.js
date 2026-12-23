import { VIEW_WIDTH } from '../../config.js';
import { LURE } from '../../data/lure.js';
import { clamp } from '../../lib/math.js';
import { frightenFromPosts } from './lure-fright.js';
import { goalOf, herHero, isStopDone, stopOf } from './lure-path.js';
import { goThrough, steer } from './lure-steer.js';

const REACHED = 10;
const HEARD = VIEW_WIDTH / 2 + 40;

// what she knows of the stop she is going to: how long the hero has been near, the wave that was on
// then and how long ago the next one came, how many raiders have run from her there and how long ago
const NEW_STOP = { met: 0, wave: null, since: 0, ran: 0, ranFor: 0 };

export const createLures = (lures = []) =>
  lures.map((lure) => ({
    ...lure,
    ...NEW_STOP,
    state: 'unlit',
    stop: 0,
    time: 0,
    x: lure.from,
    y: lure.stops[0].y,
    leg: { x: lure.from, y: lure.stops[0].y },
    vx: 0,
    vy: 0,
    heading: 0,
    streams: false,
    behind: lure.stops[0].behind ? 1 : 0,
    glow: 0,
    trail: [],
    fled: { wave: null, count: 0 },
  }));

const isAbroad = ({ state }) => state !== 'unlit' && state !== 'gone';

export const luresAbroad = (game) => (game.lures ?? []).filter(isAbroad);

// how near her light is to a spot, 1 upon it and 0 at `reach`, weaker while she kindles or goes
export function lureNear(game, { x, y }, reach) {
  const shares = luresAbroad(game).map(
    (lure) => lure.glow * (1 - Math.hypot(lure.x - x, lure.y - y) / reach),
  );

  return clamp(Math.max(0, ...shares), 0, 1);
}

function breathe(game, lure) {
  if (Math.abs(lure.x - game.camera.x - VIEW_WIDTH / 2) < HEARD) {
    game.io.sfx('lureBreath', false, { x: lure.x });
  }
}

function goOn(game, lure) {
  Object.assign(lure, {
    ...NEW_STOP,
    stop: lure.stop + 1,
    leg: { x: lure.x, y: stopOf(lure).y },
    state: lure.stop + 1 < lure.stops.length ? 'drifting' : 'leaving',
  });
  breathe(game, lure);
}

// the ticks he has been near her here, and those since a wave came that was not there when he did
function countStay({ stage }, lure, heroX) {
  if (heroX < stopOf(lure).x - LURE.meet && lure.met === 0) {
    return;
  }

  lure.met++;
  lure.wave ??= stage.waveIndex;
  lure.since += stage.waveIndex > lure.wave ? 1 : 0;
  lure.ranFor += lure.ran > 0 ? 1 : 0;
}

const MOVE = {
  drifting(_game, lure) {
    if (lure.x >= stopOf(lure).x - REACHED) {
      lure.state = 'waiting';
    }
  },

  waiting(game, lure, heroX) {
    countStay(game, lure, heroX);
    frightenFromPosts(game, lure);
    if (isStopDone(game, lure, heroX)) {
      goOn(game, lure);
    }
  },

  leaving(_game, lure) {
    if (lure.x >= lure.out - REACHED) {
      lure.state = 'passing';
    }
  },
};

function glowOn(lure) {
  if (lure.state === 'passing') {
    lure.glow = Math.max(0, lure.glow - 1 / LURE.passing);
    lure.state = lure.glow === 0 ? 'gone' : 'passing';
    return;
  }

  const full = lure.state === 'waiting' ? 1 : 0.85;
  lure.glow += clamp(full - lure.glow, -0.01, 1 / LURE.kindle);
}

function leaveTrail(lure) {
  if (lure.time % 2 === 0) {
    lure.trail.push({ x: lure.x, y: lure.y });
    lure.trail.splice(0, lure.trail.length - LURE.trail);
  }
}

// a stop may keep her behind what stands in the zone, on her way to it and till she is well past it
function keepBehind(lure) {
  const lastStop = lure.stops[lure.stop - 1];
  const isHidden = stopOf(lure)?.behind || (lastStop?.behind && lure.x < lastStop.x + LURE.about);

  lure.behind = clamp(lure.behind + (isHidden ? 1 : -1) / LURE.steps, 0, 1);
}

function live(game, lure) {
  lure.time++;

  if (lure.state === 'passing') {
    goThrough(lure);
  } else {
    const heroX = herHero(game).x;
    steer(lure, goalOf(game, lure, heroX), heroX);
    MOVE[lure.state](game, lure, heroX);
  }

  glowOn(lure);
  leaveTrail(lure);
  keepBehind(lure);
}

const isHerZone = (game, { zone }) => game.stage.zoneIndex === zone && !game.stage.exit;

// before him from the first, wherever on her way he comes in
function kindle(game, lure) {
  const heroX = herHero(game).x;
  if (isHerZone(game, lure) && heroX >= lure.from - LURE.ahead) {
    const x = Math.max(lure.from, heroX + LURE.shy);
    Object.assign(lure, { state: 'drifting', x, leg: { ...lure.leg, x } });
    breathe(game, lure);
  }
}

export function updateLures(game) {
  for (const lure of game.lures) {
    if (lure.state === 'unlit') {
      kindle(game, lure);
    } else if (isAbroad(lure)) {
      lure.state = isHerZone(game, lure) ? lure.state : 'passing';
      live(game, lure);
    }
  }
}
