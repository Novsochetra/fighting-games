import { layPieces, behindSteps } from './stretch-behind.js';
import { drawStretchGround } from './stretch-ground.js';
import { stretchShading } from './stretch-shading.js';
import { glowSteps, shadeSteps } from './stone-light.js';
import { isLive } from './stretch-pieces.js';
import { stripLooks } from './strip-looks.js';
import { stripStretchSteps } from './strip-stretch.js';
import { dressLights } from './tile-dress.js';

function* groundSteps(context, { looks, tiles, ...ground }) {
  if (looks) {
    yield* stripStretchSteps(context, { ...ground, looks, tiles });
  } else {
    drawStretchGround(context, ground);
  }
}

// lays a stretch's picture: what is behind its ground, the ground, its dressing, then the shade and
// the lamps' light on the stone. Laid whole it holds a frame for a tenth of a second and more, so it
// goes in steps, a little work each; what it comes to is what a frame draws over the picture
export function* layingSteps(context, { stretch, terrain, tiles, shade, pieces, height }) {
  const { masses, placed } = pieces;
  const shading = stretchShading(stretch.shading, shade);
  const still = placed.filter((piece) => !isLive(piece));
  const looks = stretch.shading?.strip ? stripLooks(stretch.worn, shade) : null;
  const behind = { stretch, terrain, tiles, shading, looks, masses, still };
  yield* behindSteps(context, behind);
  yield;

  const stone = { stretch, createCanvas: tiles.createCanvas, shade, height };
  yield* shadeSteps(context, { ...stone, walls: true });
  yield* groundSteps(context, { stretch, terrain, masses, shading, height, looks, tiles });
  yield;

  layPieces(
    context,
    still.filter((piece) => !piece.behind),
  );
  yield;

  yield* shadeSteps(context, stone);
  const glows = yield* glowSteps(context, stone);

  return { behind, glows, lights: dressLights(still) };
}
