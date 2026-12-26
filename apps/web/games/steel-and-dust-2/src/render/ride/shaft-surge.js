import { VIEW_WIDTH } from '../../config.js';
import { clamp, smoothstep } from '../../lib/math.js';

const STRIP = 4;
// how high the wave stands over the water it leaves
const SWELL = 5;
// how far up its slope the white of it breaks, as a share of the rise
const BREAKS = 0.3;
// over how much of the rise the flood's own deeper water comes in behind its front
const DEEPENS = 0.35;
const WALLS = 32;

// how far the flood has come up at a column, from 0 before its front is there to 1 behind it
function risenAt({ source, starts, pace, rise }, column, time) {
  return clamp((time - starts - Math.abs(column - source) / pace) / rise, 0, 1);
}

const isBrimming = ({ brims: [left, right] }, column) => column >= left && column < right;

// a full basin has no slope to hide where the flood's own water begins, so there it begins under the
// white of its front: more and more so from the basin's walls in, or it would end upright at them
function beginsAt({ brims: [left, right] }, column) {
  const within = Math.min(column - left, right - column);

  return BREAKS * clamp(within / WALLS, 0, 1);
}

const isReached = (surge, column, share) => share > beginsAt(surge, column);

// how much of it there is at a column: no upright edge runs on under the white
export const surgeDepth = (surge, column, time) =>
  clamp((risenAt(surge, column, time) - beginsAt(surge, column)) / DEEPENS, 0, 1);

// how many rows under its last level the water stands at a column: a basin that is full already
// (`brims`: [left, right]) only feels the wave go by
export function surgeDrop(surge, column, time) {
  const share = risenAt(surge, column, time);
  const climbs = isBrimming(surge, column) ? 0 : surge.climbs;

  return Math.round(climbs * (1 - smoothstep(share)) - SWELL * Math.sin(Math.PI * share));
}

const isOver = (surge, time) =>
  risenAt(surge, 0, time) === 1 && risenAt(surge, VIEW_WIDTH, time) === 1;

function drawStrips(context, { image, left, top, time, surge, comes }, lies) {
  for (let x = 0; x < image.width; x += STRIP) {
    const row = lies(left + x, risenAt(surge, left + x, time));
    if (row !== null) {
      context.globalAlpha = comes ? surgeDepth(surge, left + x, time) : 1;
      const wide = Math.min(STRIP, image.width - x);
      context.drawImage(image, x, 0, wide, image.height, left + x, top + row, wide, image.height);
    }
  }

  context.globalAlpha = 1;
}

function drawSheet(context, look) {
  const { image, left, top, time, surge } = look;
  if (isOver(surge, time)) {
    context.drawImage(image, left, top);

    return;
  }

  drawStrips(context, { ...look, comes: true }, (column, share) =>
    isReached(surge, column, share) ? surgeDrop(surge, column, time) : null,
  );
}

// the white front, a picture that runs to the right, turned round for the other way
function drawFront(context, { image, line, time, surge }, way) {
  const { source, starts, pace, rise } = surge;
  const gone = (time - starts - rise * BREAKS) * pace;
  const x = Math.round(source + way * gone);
  if (gone <= 0 || x < -image.width || x > VIEW_WIDTH + image.width) {
    return;
  }

  context.save();
  context.translate(x, line + surgeDrop(surge, x, time));
  context.scale(way, 1);
  context.drawImage(image, -image.width, surge.line - image.height);
  context.restore();
}

const DRAW = {
  // the flood itself, behind its front
  sheet: drawSheet,

  // what lies on the water until the front has passed it
  before: (context, look) =>
    drawStrips(context, look, (column, share) => (isReached(look.surge, column, share) ? null : 0)),

  front: (context, look) => [1, -1].forEach((way) => drawFront(context, look, way)),
};

// a flood that breaks in at one place (`surge`): `source`, the column it comes from; `starts`, its
// tick; `pace`, the pixels a tick its front runs both ways; `rise`, the ticks a column takes to
// come up its `climbs` rows. A layer has one `part` in it
export function drawSurge(context, { layer, image, top, layout }) {
  const { time, water } = layout;
  const { surge, x: left = 0 } = layer;
  DRAW[surge.part](context, { image, left, top, line: water, time, surge });
}
