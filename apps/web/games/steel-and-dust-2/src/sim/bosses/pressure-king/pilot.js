import { END } from '../../../data/enemies/pressure-king-beats.js';
import { kingSpots } from '../../../data/enemies/pressure-king-spots.js';
import { clamp, shareOver, smoothstep } from '../../../lib/math.js';
import { bodyPoint } from '../../fighters/body-point.js';

const SEATED = ['ko', 1];
// his feet on the lower rim of the window, and the whole of him under it before he looks out
const SILL = 18;
const TALL = 39;
const CLIMBS = 14;
const HOP = { far: 34, up: 22 };
const RUN = 74;
const STRIDE = 5;
const SHAKES = 7;
const EDGE = 30;
const BUBBLE_UP = 25;
const RISES = { from: 2, high: 250, far: 46 };
const LOOKS = { out: 0, runs: [1, 2], fist: 3 };

const sillOf = (boss) => {
  const [ahead, up] = kingSpots(SEATED).window;

  return bodyPoint(boss, { ahead, up: up - SILL });
};

// he runs for the open side of the dock, where there is room to be seen
export const wayOut = ({ duel, x, facing }) => Math.sign(duel.middle - x) || facing;

const landsAt = (boss) => sillOf(boss).x + wayOut(boss) * HOP.far;

const stopsAt = (boss) => {
  const { left, right } = boss.duel;

  return clamp(landsAt(boss) + wayOut(boss) * RUN, left + EDGE, right - EDGE);
};

function atWindow(boss, time) {
  const sill = sillOf(boss);
  const turns = END.looks.filter((beat) => time >= beat).length;

  return {
    ...{ frame: LOOKS.out, x: sill.x, facing: turns % 2 ? -boss.facing : boss.facing },
    ...{ y: sill.y + TALL * (1 - smoothstep((time - END.peeks) / CLIMBS)), over: sill.y },
  };
}

function hopping(boss, time) {
  const sill = sillOf(boss);
  const share = shareOver([END.hops, END.runs], time);
  const up = HOP.up * 4 * share * (1 - share);

  return {
    ...{ frame: LOOKS.runs[0], facing: wayOut(boss), x: sill.x + wayOut(boss) * HOP.far * share },
    y: sill.y + (boss.y - sill.y) * share * share - up,
  };
}

function running(boss, time) {
  const from = landsAt(boss);
  const share = shareOver([END.runs, END.stops], time);

  return {
    ...{ frame: LOOKS.runs[Math.floor(time / STRIDE) % 2], facing: wayOut(boss) },
    ...{ x: from + (stopsAt(boss) - from) * share, y: boss.y },
  };
}

function shaking(boss, time) {
  const isUp = time >= END.fist && Math.floor((time - END.fist) / SHAKES) % 2 === 0;
  const hop = time >= END.fist && isUp ? 2 : 0;

  return {
    ...{ frame: isUp ? LOOKS.fist : LOOKS.out, facing: -wayOut(boss) },
    ...{ x: stopsAt(boss), y: boss.y - hop },
  };
}

function inBubble(boss, time) {
  const share = shareOver([END.flies, END.away], time);
  const sways = Math.round(Math.sin((time - END.flies) * 0.14) * 3);

  return {
    ...{ isInBubble: true, facing: -wayOut(boss) },
    x: stopsAt(boss) + wayOut(boss) * RISES.far * share + (time > END.flies ? sways : 0),
    y: boss.y - BUBBLE_UP - RISES.high * share ** RISES.from,
  };
}

const PARTS = [
  [END.hops, atWindow],
  [END.runs, hopping],
  [END.stops, running],
  [END.bubble, shaking],
  [END.away, inBubble],
];

// where the small pilot is at a tick of his machine's end: null before he looks out, and once he has flown off
export function pilotAt(boss, time) {
  if (time < END.peeks) {
    return null;
  }

  return PARTS.find(([until]) => time < until)?.[1](boss, time) ?? null;
}
