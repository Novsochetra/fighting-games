import { VIEW_HEIGHT, VIEW_WIDTH } from '../../../config.js';
import { clamp } from '../../../lib/math.js';
import { highestSurfaceAt } from '../../../data/missions/terrain.js';
import { trait } from './motion.js';
import { floodRowAt, waterRowAt } from './water-row.js';

const SALT = 43000;
const LIFE = 26;
// the drop stands up out of the water for a blink before its ring spreads
const SPIKE_TICKS = 3;
const REACH = 5;
const BRIGHT = 0.85;
// `count` is right for this many rows of water; more of it seen takes more rings, up to twice
const ROWS = 30;
const MOST = 2;

// a ring outlives a splash, so its spot is one of the road's, not of the screen's: `count` drops to
// a screen's width of road, each ring over before its drop falls somewhere else
function dropOn(stretch, slot, tick) {
  const time = tick + slot * 11;
  const seed = Math.floor(time / LIFE) * 97 + stretch * 1009 + SALT;
  const x = (stretch + trait(seed, slot)) * VIEW_WIDTH;

  return { x: Math.floor(x), age: time % LIFE, share: trait(seed, slot + 500), slot };
}

export function ringSpots({ effect, tick, cameraX }) {
  const first = Math.floor(cameraX / VIEW_WIDTH);
  const from = Math.max(effect.from, cameraX);
  const to = Math.min(effect.to, cameraX + VIEW_WIDTH);

  return [first, first + 1].flatMap((stretch) =>
    Array.from({ length: effect.count * MOST }, (_, slot) => dropOn(stretch, slot, tick)).filter(
      ({ x }) => x >= from && x < to,
    ),
  );
}

function drawSpike(painter, { x, row }) {
  painter.alpha(0.9).rect(x, row - 3, 1, 3);
  painter
    .alpha(0.5)
    .rect(x - 1, row - 1, 1, 1)
    .rect(x + 1, row - 1, 1, 1);
}

// seen almost edge on, a ring is two short dashes with its near side a row under them, and its far
// side a row over them where the water before the viewer is seen (`far`)
export function ringParts(x, row, { grow, reach, far }) {
  const half = Math.round(2 + grow * reach);
  const side = Math.max(1, Math.round(2.5 - grow * 1.5));
  const near = { x: x - half + side, y: row + 1, width: (half - side) * 2 + 1, share: 1 };
  const parts = [
    { x: x - half, y: row, width: side, share: 0.9 },
    { x: x + half - side + 1, y: row, width: side, share: 0.9 },
    near,
  ];

  return far ? [...parts, { ...near, y: row - 1, share: 0.55 }] : parts;
}

function drawRing(painter, { x, row, age, near }) {
  if (age < SPIKE_TICKS) {
    drawSpike(painter, { x, row });

    return;
  }

  const grow = (age - SPIKE_TICKS) / (LIFE - SPIKE_TICKS);
  const shape = { grow, reach: REACH * (0.7 + near), far: near > 0 };
  for (const part of ringParts(x, row, shape)) {
    painter.alpha(BRIGHT * (1 - grow) * part.share).rect(part.x, part.y, part.width, 1);
  }
}

// the water's row where it lies over everything at a spot of the road, or null where a drop meets
// a deck or the ground first
export function openWaterAt(game, worldX) {
  const row = waterRowAt(game, worldX);

  return row !== null && row < highestSurfaceAt(game.terrain, worldX) ? row : null;
}

// the water rain rings at a spot, and the rows of it seen before the viewer: a flood's sheet lies
// before the road down to the screen's edge, a pool or a lake only where it is open
export function rainedOn({ ringDepth }, game, worldX) {
  const flood = floodRowAt(game, worldX);
  if (flood !== null) {
    return { row: flood, rows: Math.max(0, ringDepth ?? VIEW_HEIGHT - 3 - flood) };
  }

  const row = openWaterAt(game, worldX);

  return row === null ? null : { row, rows: ringDepth ?? 0 };
}

const crowd = (count, rows) => count * clamp(rows / ROWS, 0.5, MOST);

function ringOn({ effect, game, zoneLeft }, spot) {
  const water = rainedOn(effect, game, zoneLeft + spot.x);
  if (!water || spot.slot >= crowd(effect.count, water.rows)) {
    return null;
  }

  const down = Math.round(spot.share * water.rows);

  return { ...spot, row: water.row + down, near: clamp(down / 50, 0, 1) };
}

// rain on water spreads in rings: along its surface, and down over the rows of it seen before the
// viewer (`ringDepth`), the nearer the wider
export function drawRainRings(painter, { effect, tick, cameraX, colors, game }) {
  const zoneLeft = Math.round(game.camera.x) - cameraX;
  const rings = ringSpots({ effect, tick, cameraX })
    .map((spot) => ringOn({ effect, game, zoneLeft }, spot))
    .filter(Boolean);
  if (!rings.length) {
    return;
  }

  painter.use(colors.rain);
  for (const { x, row, age, near } of rings) {
    drawRing(painter, { x: x - cameraX, row, age, near });
  }
}
