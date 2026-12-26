import { FLOOD } from '../../../data/flood.js';
import { depthAt, floodAt, surfaceAt } from '../../../data/missions/floods.js';
import { CLEAR_LINES, clearFrame, playedFrame } from './clear-art.js';

// a mark lies on the water, not on its far edge: this many rows under the line
const LOW = 2;
// a wader's legs stand in his wake's picture this far from its left edge
const WADER = 42;
const STILL = 0.3;

const stirred = {
  splash: { name: 'splash-s', lives: FLOOD.splashTicks, low: 1 },
  plunge: { name: 'splash-l', lives: FLOOD.splashTicks, low: 1 },
  ring: { name: 'ring', lives: FLOOD.ringTicks, low: LOW },
};

function stamp(context, image, { name, left, row, flood }) {
  const x = Math.round(left);
  const y = row - CLEAR_LINES[name];
  if (!flood?.basin) {
    context.drawImage(image, x, y);

    return;
  }

  // a basin's walls stand over its water: no foam lies on their stone
  const from = Math.max(x, Math.ceil(flood.from));
  const wide = Math.min(x + image.width, Math.floor(flood.to)) - from;
  if (wide > 0) {
    context.drawImage(image, from - x, 0, wide, image.height, from, y, wide, image.height);
  }
}

function drawStirs(context, flood, { art, terrain }) {
  for (const { kind, x, time } of flood.stirs) {
    const { name, lives, low } = stirred[kind];
    const picture = playedFrame(art, name, time / lives);
    if (picture) {
      const left = x - picture.image.width / 2;
      stamp(context, picture.image, { name, left, row: surfaceAt(terrain, x) + low, flood });
    }
  }
}

const wades = ({ terrain }, fighter) =>
  !fighter.removed && !fighter.airborne && depthAt(terrain, fighter.x, fighter.y) > 0;

function drawWader(context, { x, vx }, { art, terrain, tick }) {
  const moves = Math.abs(vx) > STILL;
  const name = moves ? 'wake' : 'wade';
  const picture = clearFrame(art, name, { tick: tick * 1.6 + x });
  if (!picture) {
    return;
  }

  const back = moves && vx < 0;
  const { width } = picture.image;
  const legs = back ? width - WADER : WADER;
  const left = x - (moves ? legs : width / 2);
  const place = { left, row: surfaceAt(terrain, x) + LOW, flood: floodAt(terrain, x) };
  stamp(context, back ? picture.turned : picture.image, { name, ...place });
}

function drawWaders(context, { game, art }) {
  const { terrain, tickCount: tick } = game;
  for (const fighter of game.fighters) {
    if (floodAt(terrain, fighter.x) && wades(game, fighter)) {
      drawWader(context, fighter, { art, terrain, tick });
    }
  }
}

export function drawLaps(context, { edges, row, from, to }, { art, tick }) {
  for (const { x, side } of edges) {
    const frame = clearFrame(art, 'flood-lap', { tick: tick * 0.8 + x });
    if (frame && x > from - 16 && x < to + 16) {
      const image = side < 0 ? frame.image : frame.turned;
      stamp(context, image, { name: 'flood-lap', left: side < 0 ? x - image.width : x, row });
    }
  }
}

export function drawMarks(context, floods, { game, art }) {
  for (const flood of floods) {
    drawStirs(context, flood, { art, terrain: game.terrain });
  }

  drawWaders(context, { game, art });
}
