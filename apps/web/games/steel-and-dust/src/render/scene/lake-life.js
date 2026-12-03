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

function openStretchesBetweenHulls({ cameraX, span, boats }) {
  let stretches = [
    [Math.max(span.from, cameraX + 30), Math.min(span.to, cameraX + VIEW_WIDTH - 30)],
  ];
  for (const boat of boats ?? []) {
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

function pointAlongOpenWater(stretches, share) {
  let remaining = share * stretches.reduce((sum, [from, to]) => sum + to - from, 0);
  for (const [from, to] of stretches) {
    if (remaining < to - from) {
      return from + remaining;
    }

    remaining -= to - from;
  }

  return null;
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

  const x = pointAlongOpenWater(
    openStretchesBetweenHulls({ cameraX, span, boats }),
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
  // the convoy sails with the camera, so the open water between its hulls stays put for a leap; a
  // raiders' boat racing in would move it, and the fish with it, mid-air. It passes over the fish
  drawLeap(painter.context, sheets, { tick, cameraX, span, boats: game.boats.filter(isConvoy) });
  drawFlock(painter.context, sheets, { tick, cameraX });
}
