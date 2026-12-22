import { FLOOD } from '../../../data/flood.js';
import { depthAt, floodAt, surfaceAt } from '../../../data/missions/floods.js';
import { MARKS, stampMark } from './water-sheet.js';

// a mark lies on the water, not on its far edge: this many rows under the line
const LOW = 2;
// a wader's legs stand in his wake's picture this far from its left edge
const WADER = 42;
// the crest stands this far from the left edge of the surge's picture
const CREST = 129;
const STILL = 0.3;

// ticks to a frame of what goes round
const PERIOD = 13;

const stirred = {
  splash: { name: 'splash-s', lives: FLOOD.splashTicks, low: 1 },
  plunge: { name: 'splash-l', lives: FLOOD.splashTicks, low: 1 },
  ring: { name: 'ring', lives: FLOOD.ringTicks, low: LOW },
};

const widthOf = (name) => MARKS[name][1];

function drawStirs(context, flood, { image, terrain }) {
  for (const { kind, x, time } of flood.stirs) {
    const { name, lives, low } = stirred[kind];
    const frames = MARKS[name][3];
    const frame = Math.min(frames - 1, (time / lives) * frames);
    const row = surfaceAt(terrain, x) + low;
    stampMark(context, image, { name, frame, left: x - widthOf(name) / 2, row });
  }
}

const wades = ({ terrain }, fighter) =>
  !fighter.removed && !fighter.airborne && depthAt(terrain, fighter.x, fighter.y) > 0;

// the water round a wader's legs: a ring that breathes while he stands, and as he goes the wave
// before him and the wake behind
function wadeOf({ x, vx }) {
  if (Math.abs(vx) <= STILL) {
    return { name: 'wade', left: x - widthOf('wade') / 2 };
  }

  return vx < 0
    ? { name: 'wake-back', left: x - widthOf('wake') + WADER }
    : { name: 'wake', left: x - WADER };
}

function drawWaders(context, { game, image }) {
  const { terrain, tickCount: tick } = game;
  for (const fighter of game.fighters) {
    if (floodAt(terrain, fighter.x) && wades(game, fighter)) {
      const row = surfaceAt(terrain, fighter.x) + LOW;
      const frame = (tick * 1.6 + fighter.x) / PERIOD;
      stampMark(context, image, { ...wadeOf(fighter), frame, row });
    }
  }
}

function drawSurge(context, flood, { image, terrain, tick }) {
  const row = flood.surge ? surfaceAt(terrain, flood.surge.x) : null;
  if (row !== null) {
    const left = flood.surge.x - CREST;
    stampMark(context, image, { name: 'surge', frame: (tick * 2) / PERIOD, left, row });
  }
}

export function drawLaps(context, { edges, row, from, to }, { image, tick }) {
  for (const { x, side } of edges) {
    if (x > from - 16 && x < to + 16) {
      const name = side < 0 ? 'lap' : 'lap-back';
      const left = side < 0 ? x - widthOf(name) : x;
      stampMark(context, image, { name, frame: (tick * 0.8 + x) / PERIOD, left, row });
    }
  }
}

export function drawMarks(context, floods, { game, image }) {
  const { terrain, tickCount: tick } = game;
  for (const flood of floods) {
    drawSurge(context, flood, { image, terrain, tick });
    drawStirs(context, flood, { image, terrain });
  }

  drawWaders(context, { game, image });
}
