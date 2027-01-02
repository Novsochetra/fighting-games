import { FX_SPRITES, WORLD_SIZE } from '../../data/fx-sprites.js';
import { clamp, shareOver } from '../../lib/math.js';
import { flicker } from './fine-pixels.js';
import { drawFxFrame } from './fx-sheets.js';

// the three paintings of the hot floor, cracked, warm and red-hot: from which share of the sign to which each spreads,
// and how far it goes past what is struck
const HEATS = [
  { from: 0, to: 0.4, past: 5 },
  { from: 0.3, to: 0.66, past: 2 },
  { from: 0.6, to: 0.88, past: 0 },
];
// the rows of a floor in the paintings, over it and under it
const ROWS = { over: 14, under: 24 };
// where a heat ends it ends torn: each band of rows stops a little sooner or later than the next
const BAND = 3;
const TORN = [0, 2, -2, 3, 1, -3, -1];
const HOPS = { apart: 19, aside: 9, lasts: 26, low: 5, high: 11 };

const tornAt = (i) => TORN[i % TORN.length];

export function heatSpans({ from, to, start, share, cools = 0 }) {
  const warmth = share * (1 - cools);

  return HEATS.map((heat) => {
    const reach = shareOver([heat.from, heat.to], warmth);
    const near = Math.min(from, to) - heat.past;
    const far = Math.max(from, to) + heat.past;

    return { near: start + (near - start) * reach, far: start + (far - start) * reach };
  });
}

function layBand({ context }, image, { dock, heat, span, floor, i }) {
  const { frameWidth, anchorY } = FX_SPRITES.kingHeat;
  const near = clamp(Math.round(span.near - dock.left + tornAt(i)), 0, frameWidth);
  const far = clamp(Math.round(span.far - dock.left + tornAt(i + 3)), 0, frameWidth);
  const y = floor - ROWS.over + i * BAND;
  if (span.far > span.near && far > near) {
    context.drawImage(
      ...[image, heat * frameWidth + near, y - dock.floor + anchorY, far - near, BAND],
      ...[Math.round(dock.left) + near, y, far - near, BAND],
    );
  }
}

export function hoppingStones({ near, far }, { share, time }) {
  const stones = [];
  for (let i = Math.ceil(near / HOPS.apart); i * HOPS.apart < far; i++) {
    const clock = time + i * 11;
    const beat = Math.floor(clock / HOPS.lasts);
    const age = (clock % HOPS.lasts) / HOPS.lasts;
    const high = HOPS.low + HOPS.high * share * flicker(i, beat);
    if (flicker(i + 7, beat) < 0.25 + share / 2) {
      const aside = (flicker(i + 3, beat) - 0.5) * HOPS.aside;
      stones.push({ x: i * HOPS.apart + aside, up: 4 * age * (1 - age) * high, seed: i });
    }
  }

  return stones;
}

function drawStones(painter, sheets, { floor, span, share, time }) {
  const { frames } = FX_SPRITES.kingChip;
  for (const { x, up, seed } of hoppingStones(span, { share, time })) {
    drawFxFrame(painter, sheets, {
      ...{ name: 'kingChip', frame: Math.abs(seed) % frames, scale: WORLD_SIZE },
      ...{ x: Math.round(x), y: Math.round(floor - up) },
    });
  }
}

// the dock's own stones heat up where he will strike. `dock` is the left end of the dock and its floor, where the
// paintings lie; `floor` is the one that is struck, which may be a ledge over it
export function drawHeat(painter, sheets, sign) {
  if (!sheets.ready.kingHeat) {
    return;
  }

  const { dock, share, time, cools = 0 } = sign;
  const floor = Math.round(sign.floor);
  const spans = heatSpans(sign);
  spans.forEach((span, heat) => {
    for (let i = 0; i * BAND < ROWS.over + ROWS.under; i++) {
      layBand(painter, sheets.images.kingHeat, { dock, heat, span, floor, i });
    }
  });

  if (cools === 0) {
    drawStones(painter, sheets, { floor, span: spans[0], share, time });
  }
}
