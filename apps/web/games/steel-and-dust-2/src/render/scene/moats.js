import { GROUND_Y, VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { drawGlints } from './ambient/glints.js';
import { drawMoatSplashes } from './moat-splashes.js';

// the light on the ripples of the moat painted behind the breach is the lake's own glints, a few
// to the breach just under the road, the nearer ones lower down throwing longer dashes, seeded
// apart from the lake's so they keep a beat of their own; the water a body falls in lies out of
// sight below the screen
const RIPPLES = { count: 5, top: GROUND_Y + 6, depth: 4, seed: 900 };
// a glint flashing as a star reaches this far above and below its row
const STAR_ARM = 2;
// a dry gully's earth and walls are the road's own, darkened more the deeper they lie, in bands
// of this many rows from this much at the brim, with a dark lip under the road's edge
const GULLY_SHADES = [0.45, 0.6, 0.75, 0.9];
const GULLY_BAND = 8;
const GULLY_LIP = 2;
// a moat that lies still under the last of the evening has its own light painted on it
const STILL = 'still';

// the moat painted on the back plate shows through the breach, so all that is drawn in it is the
// light on its ripples, cut off at its banks
function drawMoat(painter, { from, to }, { cameraX, tick, glints }) {
  const context = painter.context;
  const effect = {
    ...RIPPLES,
    bottom: RIPPLES.top + RIPPLES.depth,
    drift: 1,
    left: from,
    span: to - from,
  };

  context.save();
  context.beginPath();
  context.rect(from, RIPPLES.top - STAR_ARM, to - from, RIPPLES.depth + STAR_ARM * 2 + 1);
  context.clip();
  // the glints are laid out on the screen, as the lake's are, so the world's scroll is undone
  context.translate(cameraX, 0);
  drawGlints(painter, { effect, tick, cameraX, colors: { glints } });
  context.restore();
}

// a cross-section of the road from its row `row` down, laid along the gully in the world's columns
// so it runs on from the banks' own
function drawEarth(context, { image, row }, { from, width, height }) {
  const tile = image.width;
  for (let x = from; x < from + width;) {
    const sourceX = ((x % tile) + tile) % tile;
    const run = Math.min(tile - sourceX, from + width - x);
    context.drawImage(image, sourceX, row, run, height, x, GROUND_Y, run, height);
    x += run;
  }
}

// each bank's rock face runs down into the gully: the left bank's as painted, the right's mirrored
function drawWalls(context, cliff, { from, to, height }) {
  const { image, mirrored } = cliff;
  const rise = Math.min(height, image.height);
  context.drawImage(image, 0, 0, image.width, rise, from, GROUND_Y, image.width, rise);
  context.drawImage(
    mirrored,
    0,
    0,
    image.width,
    rise,
    to - image.width,
    GROUND_Y,
    image.width,
    rise,
  );
}

// a road whose back plate paints no water under its breach (a gully in the jungle) cuts it from its
// own paving, under the shade of a ravine drawn as wide as the breach, so it never looks pasted on;
// if either fails to load, the road's body between its banks' rock faces, darker the deeper it
// goes, so the far scenery never shows through a hole in the road
function drawGully(painter, { from, to }, { colors, ground, deep, cliff, picture }) {
  const gully = { from, to, width: to - from, height: VIEW_HEIGHT - GROUND_Y };
  if (picture?.ready && ground?.ready) {
    const ravine = { ...gully, height: picture.image.height };
    drawEarth(painter.context, { image: ground.image, row: ground.top }, ravine);
    painter.context.drawImage(picture.image, from, GROUND_Y, gully.width, ravine.height);

    return;
  }

  painter.use(colors.earth).rect(from, GROUND_Y, gully.width, gully.height);
  if (deep?.ready) {
    drawEarth(painter.context, { image: deep.image, row: deep.from }, gully);
  }

  if (cliff?.ready) {
    drawWalls(painter.context, cliff, gully);
  }

  GULLY_SHADES.forEach((shade, i) => {
    painter
      .alpha(shade)
      .use(colors.shade)
      .rect(from, GROUND_Y + i * GULLY_BAND, gully.width, GULLY_BAND);
  });
  painter.alpha(1).use(colors.shade).rect(from, GROUND_Y, gully.width, GULLY_LIP);
}

export function drawMoats(painter, { water, cameraX, tick, glints, gully, summons, sheets }) {
  for (const span of water ?? []) {
    // a gap open to the air shows the far scenery through it, and nothing splashes in it; a pool's
    // own water is laid over the road's feet instead (pool-water.js)
    if (!span.air && span.to > cameraX && span.from < cameraX + VIEW_WIDTH) {
      if (gully && !span.pool) {
        drawGully(painter, span, gully);
      } else if (!span.pool && span.wash !== STILL) {
        drawMoat(painter, span, { cameraX, tick, glints });
      }

      drawMoatSplashes(painter, span, { summons, sheets });
    }
  }
}
