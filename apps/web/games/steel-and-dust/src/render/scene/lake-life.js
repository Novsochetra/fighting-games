import { VIEW_WIDTH } from '../../config.js';
import { LAKE } from '../../data/boats.js';
import { LAKE_LIFE } from '../../data/lake-life.js';
import { LAKE_SPRITES } from '../../data/lake-sprites.js';
import { isConvoy } from '../../sim/hazards/boat-motion.js';
import { trait } from './ambient/motion.js';
import { drawLakeFrame } from './lake-sprites.js';

const FLOCK_SALT = 5100;
const LEAP_SALT = 5300;
const FISH_FRAMES = 4;
// drawn behind the boats, a fish leaping where a hull lies would spring out of its deck
const FISH_HALF_WIDTH = LAKE_SPRITES.fish.frameWidth / 2;

// the open water a fish leaps from is measured from the convoy's hulls, not from the screen's edges,
// so it keeps its spot as the camera pans: between them, and this far out past the first and last
const CONVOY_REACH = 60;

function waterAround({ cameraX, span, boats }) {
  if (!boats.length) {
    return [Math.max(span.from, cameraX + 30), Math.min(span.to, cameraX + VIEW_WIDTH - 30)];
  }

  const from = Math.min(...boats.map((boat) => boat.x)) - CONVOY_REACH;
  const to = Math.max(...boats.map((boat) => boat.x + boat.width)) + CONVOY_REACH;

  return [Math.max(span.from, from), Math.min(span.to, to)];
}

function openStretchesBetweenHulls(water, boats) {
  let stretches = [water];
  for (const boat of boats) {
    const [hullFrom, hullTo] = [boat.x - FISH_HALF_WIDTH, boat.x + boat.width + FISH_HALF_WIDTH];
    stretches = stretches.flatMap(([from, to]) =>
      [
        [from, Math.min(to, hullFrom)],
        [Math.max(from, hullTo), to],
      ].filter(([left, right]) => right > left),
    );
  }

  return stretches;
}

// a leap keeps to one stretch, so a hull's swell elsewhere in the convoy never shifts it
function pointInOneStretch(stretches, share) {
  if (!stretches.length) {
    return null;
  }

  const spot = share * stretches.length;
  const [from, to] = stretches[Math.floor(spot)];

  return from + (spot % 1) * (to - from);
}

const lakeOnScreen = (water, cameraX) =>
  (water ?? []).find((span) => span.lake && span.to > cameraX && span.from < cameraX + VIEW_WIDTH);

function drawFlock(context, sheets, { tick, cameraX }) {
  const period = Math.floor(tick / LAKE_LIFE.flockEvery);
  const age = tick - period * LAKE_LIFE.flockEvery;
  const [top, bottom] = LAKE_LIFE.flockY;
  const lead = VIEW_WIDTH + 20 - age * LAKE_LIFE.flockSpeed;
  const height = top + trait(period + FLOCK_SALT, 0) * (bottom - top);

  for (let i = 0; i < LAKE_LIFE.flockSize; i++) {
    const x = cameraX + lead + i * 18;
    const y = height - i * 6;
    const frame = Math.floor(age / LAKE_LIFE.flapTicks + i * 1.5) % 4;
    drawLakeFrame(context, sheets, { name: 'egret', frame, x, y });
  }
}

function drawLeap(context, sheets, { tick, cameraX, span, boats }) {
  const period = Math.floor(tick / LAKE_LIFE.leapEvery);
  const frame = Math.floor((tick - period * LAKE_LIFE.leapEvery) / LAKE_LIFE.leapTicks);
  if (frame >= FISH_FRAMES) {
    return;
  }

  const water = waterAround({ cameraX, span, boats });
  const x = pointInOneStretch(
    openStretchesBetweenHulls(water, boats),
    trait(period + LEAP_SALT, 0),
  );
  if (x !== null) {
    const facing = trait(period + LEAP_SALT, 1) < 0.5 ? -1 : 1;
    drawLakeFrame(context, sheets, { name: 'fish', frame, x, y: LAKE.surface + 6, facing });
  }
}

export function drawLakeLife(painter, { game, sheets, cameraX }) {
  const span = lakeOnScreen(game.terrain.water, cameraX);
  if (!span) {
    return;
  }

  const tick = game.tickCount;
  // a raiders' boat racing in would move the open water, and the fish with it, mid-air: it passes
  // over the fish
  drawLeap(painter.context, sheets, { tick, cameraX, span, boats: game.boats.filter(isConvoy) });
  drawFlock(painter.context, sheets, { tick, cameraX });
}
