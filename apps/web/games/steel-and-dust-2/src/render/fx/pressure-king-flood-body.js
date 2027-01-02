import { KING_COLORS } from '../../art/king-colors.js';
import { clamp } from '../../lib/math.js';
import { lastOf } from '../../lib/lists.js';
import { inLight } from './fine-pixels.js';
import { fillBar } from './whole-pixels.js';

const { foam, crest, charge } = KING_COLORS;
const WATER = 'ts-pool-water-back';
// the open water of the picture, with no wreck in it and under the ragged edge it has at its top; the turned picture has
// the same stretch the other way round, so the two in turn run on without a seam
const OPEN = { from: 572, width: 372, top: 10 };
const PICTURE = 1088;
const LAPS = [
  { name: WATER, from: OPEN.from },
  { name: `${WATER}-turned`, from: PICTURE - OPEN.from - OPEN.width },
];
const LOOP = OPEN.width * LAPS.length;
const COLUMN = 4;
const FLOWS = 0.35;
// how far it hangs over the dock's edge, at the least and where it runs over
const HANGS = { least: 2, most: 6 };
// it lies past both ends of the screen, or a shake shows where it stops
const SHAKEN = 8;
const LIT = { all: 0.2, face: 0.24, faceRows: 3 };

// the lift of the water's face in a column, in whole pixels
const swellAt = (i, time) =>
  Math.round(Math.sin(i * 0.32 + time * 0.07) * 0.9 + Math.sin(i * 0.13 - time * 0.04) * 0.9);

// how far down it runs over the dock's edge in a column: tongues of it that swell and draw back where they are
function hangAt(i, time) {
  const tongue =
    Math.sin(i * 0.9) + Math.sin(i * 0.37 + 2) + Math.sin(i * 0.23 - time * 0.03) * 0.7;

  return Math.round(clamp(HANGS.least + tongue * 1.6, HANGS.least, HANGS.most));
}

// neighbouring columns that lie alike are one piece: [{ x, width, lift, hang }]
export function swells({ left, right, time }) {
  const pieces = [];
  for (let i = 0; i * COLUMN < right - left; i++) {
    const [lift, hang] = [swellAt(i, time), hangAt(i, time)];
    const last = lastOf(pieces);
    if (last?.lift === lift && last.hang === hang) {
      last.width += COLUMN;
    } else {
      pieces.push({ x: left + i * COLUMN, width: COLUMN, lift, hang });
    }
  }

  return pieces;
}

// which columns of which picture lie over a stretch of the dock that the water has moved on by `along`
export function lapsOver({ along, width }) {
  const laps = [];
  for (let done = 0; done < width;) {
    const at = (((along + done) % LOOP) + LOOP) % LOOP;
    const { name, from } = LAPS[Math.floor(at / OPEN.width)];
    const into = at % OPEN.width;
    const taken = Math.min(width - done, OPEN.width - into);
    laps.push({ name, from: from + into, width: taken, offset: done });
    done += taken;
  }

  return laps;
}

function layWater(context, pictures, { x, y, width, height, along }) {
  for (const lap of lapsOver({ along, width })) {
    const { image } = pictures[lap.name];
    const source = [lap.from, OPEN.top, lap.width, height];
    context.drawImage(image, ...source, x + lap.offset, y, lap.width, height);
  }
}

// light in the water itself: its ripples are seen through it
function lightUp(context, pieces, { level, depth }) {
  context.fillStyle = charge;
  for (const { x, width, lift, hang } of pieces) {
    const y = level - lift;
    context.globalAlpha = LIT.all;
    fillBar(context, { x, y, width, height: depth + lift + hang });
    context.globalAlpha = LIT.face;
    fillBar(context, { x, y, width, height: LIT.faceRows });
  }

  context.globalAlpha = 1;
}

function picturesOf(backdrop) {
  const layers = backdrop?.zoneScenes?.byName.pool?.layers ?? [];
  const pictures = Object.fromEntries(layers.map((layer) => [layer.name, layer]));

  return LAPS.every(({ name }) => pictures[name]?.ready) ? pictures : null;
}

// the lake over the dock is the pool's own painted water, flowing to one side, with a line of foam on its face
export function drawFloodBody(context, flood, { depth, isHit, backdrop }) {
  const pictures = picturesOf(backdrop);
  const [left, right] = [flood.left - SHAKEN, flood.right + SHAKEN];
  const level = flood.floor - depth;
  const flowed = Math.floor(flood.time * FLOWS);
  const pieces = swells({ left, right, time: flood.time });
  for (const { x, width, lift, hang } of pictures ? pieces : []) {
    const y = level - lift;
    layWater(context, pictures, { x, y, width, height: depth + lift + hang, along: x + flowed });
  }

  if (isHit) {
    inLight(context, () => lightUp(context, pieces, { level, depth }));
  }

  for (const { x, width, lift } of pieces) {
    context.fillStyle = isHit || lift > 0 ? foam : crest;
    fillBar(context, { x, y: level - lift, width });
  }
}
