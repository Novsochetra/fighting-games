import { VIEW_WIDTH } from '../../config.js';
import { letGoCanvas, stretchCanvas } from './stretch-canvas.js';
import { layingSteps } from './stretch-laying.js';
import { heightOf, isLive, piecesKey, piecesOf } from './stretch-pieces.js';

function beginLaying(laid, { tiles, shade }) {
  const { stretch, terrain, pieces } = laid;
  const height = heightOf(stretch, pieces);
  const { canvas, context } = stretchCanvas(tiles, stretch, height);
  const steps = layingSteps(context, { stretch, terrain, tiles, shade, pieces, height });
  Object.assign(laid, { canvas, height, steps });
}

function takeStep(laid) {
  const { done, value } = laid.steps.next();
  if (done) {
    Object.assign(laid, value, { steps: null });
  }
}

// what stands on the stretch stays known, so a stretch laid again comes out as it was, whatever
// has landed on the road since
function letGo(laid) {
  const glows = (laid.glows ?? []).map(({ canvas }) => canvas);
  [laid.canvas, laid.behindCanvas, ...glows].forEach(letGoCanvas);
  Object.assign(laid, { canvas: null, behindCanvas: null, glows: null, steps: null });
}

const isSameGround = (laidOn, terrain) =>
  laidOn?.heights === terrain.heights && laidOn?.water === terrain.water;

// a ledge that gives way leaves a new list of decks, and a new run has one of its own: the picture is
// laid again only where it would come out another, but the birds and lizards on it all start afresh
function takeRoad(laid, { terrain, tiles }) {
  const pieces = piecesOf(laid.stretch, { terrain, tiles });
  const key = piecesKey(pieces);
  if (laid.key !== key || !isSameGround(laid.terrain, terrain)) {
    letGo(laid);
  }

  return Object.assign(laid, { terrain, pieces, key, live: pieces.placed.filter(isLive) });
}

function replaceStretch(tiles, stretch) {
  const former = tiles.laid.get(stretch.from);
  if (former) {
    letGo(former);
  }

  const laid = { stretch, canvas: null, steps: null };
  tiles.laid.set(stretch.from, laid);

  return laid;
}

function knownStretch(tiles, terrain, stretch) {
  const kept = tiles.laid.get(stretch.from);
  const laid = kept?.stretch.zone === stretch.zone ? kept : replaceStretch(tiles, stretch);
  const isKnown =
    isSameGround(laid.terrain, terrain) && laid.terrain.platforms === terrain.platforms;

  return isKnown ? laid : takeRoad(laid, { terrain, tiles });
}

// the tiles of a stretch are laid once into a picture as wide as the stretch, and each frame shows
// the part of it in view; one that comes into view before all its steps were taken is finished there
// and then, so no frame shows it half laid
export function laidStretch(tiles, terrain, { stretch, shade }) {
  const laid = knownStretch(tiles, terrain, stretch);
  if (!laid.canvas) {
    beginLaying(laid, { tiles, shade });
  }

  while (laid.steps) {
    takeStep(laid);
  }

  return laid;
}

export const laidStones = (tiles) =>
  [...(tiles?.laid.values() ?? [])]
    .filter(({ canvas, steps }) => canvas && !steps)
    .map(({ stretch, pieces, canvas, height }) => ({
      from: stretch.from,
      to: stretch.to,
      placed: pieces.placed,
      canvas,
      height,
    }));

export function letGoStretches(tiles, isNeeded = () => false) {
  for (const laid of tiles.laid.values()) {
    if (laid.canvas && !isNeeded(laid.stretch)) {
      letGo(laid);
    }
  }
}

// a stretch this near the screen is laid, and one this far from it let go: heroes who turn back find
// theirs laid again, as they walk far slower than it takes
const SOON = VIEW_WIDTH * 1.5;
const FAR = VIEW_WIDTH * 2;

const isWithin = ({ from, to }, { cameraX, roadFrom, reach }) =>
  to > Math.max(cameraX - reach, roadFrom) && from < cameraX + VIEW_WIDTH + reach;

// a step a call, as laying a whole stretch holds a frame, and the ones ahead of the heroes first, as
// they are the next to come into view; no one walks back over the ground before `roadFrom`
export function layNearStretches(tiles, terrain, { stretches, cameraX, roadFrom, shade }) {
  letGoStretches(tiles, (stretch) => isWithin(stretch, { cameraX, roadFrom, reach: FAR }));

  const near = stretches.filter((stretch) => isWithin(stretch, { cameraX, roadFrom, reach: SOON }));
  const ahead = near.filter(({ from }) => from >= cameraX);
  const behind = near.filter(({ from }) => from < cameraX);
  const next = [...ahead, ...behind]
    .map((stretch) => knownStretch(tiles, terrain, stretch))
    .find(({ canvas, steps }) => !canvas || steps);

  if (next?.steps) {
    takeStep(next);
  } else if (next) {
    beginLaying(next, { tiles, shade });
  }
}
