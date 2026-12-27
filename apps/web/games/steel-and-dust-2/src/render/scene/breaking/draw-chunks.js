import { POOL_LEVEL, isUnderShallows } from '../../../data/missions/moats.js';
import { groundAt } from '../../../sim/stage/terrain.js';
import { TURNS, chunkAt, timesOf } from './chunk-paths.js';
import { wadeColors } from '../pool-colors.js';
import { drawSplash } from './stone-splash.js';

// the walk's edge is higher than the water before it
const OFF_THE_EDGE = 3;
const SINKS = 26;
const SINK_ROWS = 14;

const inWater = (chunk, mission, x) =>
  chunk.off && isUnderShallows(mission, { x, floor: POOL_LEVEL + 1 });

// a chunk drawn down to `lowest`, the row of the water it goes down in, or whole
function drawStone(context, image, { look, turn, x, foot, lowest = Infinity }) {
  const cell = image.width / TURNS;
  const top = foot - cell;
  const rows = Math.min(cell, lowest - top);
  if (rows > 0) {
    const place = [Math.round(x - cell / 2), Math.round(top), cell, rows];
    context.drawImage(image, turn * cell, look * cell, cell, rows, ...place);
  }
}

function drawSinking(context, { chunk, image, from, age, mission }) {
  const water = POOL_LEVEL + OFF_THE_EDGE;
  const drop = water - from.y - chunk.foot;
  const { strikes } = timesOf(chunk, drop);
  const { dx, up, turn } = chunkAt(chunk, { age: Math.min(age, strikes), drop });
  const under = Math.max(0, (age - strikes) / SINKS);
  if (under < 1) {
    const foot = Math.round(water - up + under * SINK_ROWS);
    drawStone(context, image, {
      ...{ look: chunk.look, turn, x: from.x + dx, foot },
      lowest: water,
    });
  }

  drawSplash(context, {
    x: Math.round(from.x + dx),
    y: water,
    age: age - strikes,
    look: chunk.look,
    colors: wadeColors(mission.theme, from.x),
  });
}

function drawLying(context, { chunk, image, from, age, terrain }) {
  const floor = groundAt(terrain, from.x + chunk.dx) - chunk.over;
  const drop = floor - from.y - chunk.foot;
  const { dx, up, turn } = chunkAt(chunk, { age, drop });
  const foot = Math.round(floor - up);
  drawStone(context, image, { look: chunk.look, turn, x: from.x + dx, foot });
}

// `from`: the stone's middle, and the row of its top
export function drawChunks(context, { chunks, image, from, age, game, mission }) {
  const { terrain } = game;
  for (const chunk of chunks) {
    const draw = inWater(chunk, mission, from.x + chunk.dx) ? drawSinking : drawLying;
    draw(context, { chunk, image, from, age, terrain, mission });
  }
}
