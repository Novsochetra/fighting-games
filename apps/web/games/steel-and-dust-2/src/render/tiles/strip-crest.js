import { materialAt } from './auto-grid.js';
import { seededBetween } from './seeded-between.js';
import { runCellOf } from './strip-tops.js';
import { TILE, tileHash } from './tile-cells.js';

// the kit's own blades stand this many rows over a wall's top, and its turf lies this many under it
const BLADES = 6;
const TURF = [5, 8];

// a crest in the sun is a little paler than the shaded wall under it, as it stands farther off
const HAZE = 0.24;

// it is broken into runs of unlike width, each fallen a few rows more or less than the next
const RUN = [9, 22];
const DROPS = [0, 2, 1, 3, 0, 1, 2];

export function crestRuns({ from, to }) {
  const runs = [];
  for (let x = from; x < to;) {
    const seed = tileHash(x, from);
    const width = Math.min(to - x, seededBetween(RUN, seed));
    runs.push({ x, width, drop: DROPS[(seed >>> 8) % DROPS.length] });
    x += width;
  }

  return runs;
}

// a wall whose top is shut by the stone over it has no crest there
const isShut = (masses, x, top) =>
  masses.some((mass) => x >= mass.from && x < mass.to && mass.top < top && mass.bottom > top - 4);

function sliceOf(look, piece, x) {
  const column = Math.floor(x / TILE);
  const { image, sx, sy } = runCellOf(look, piece, { column, top: 0 });

  return { image, sx: sx + (x - column * TILE), sy };
}

function layColumn(context, look, { x, top, drop }) {
  const [blades, turf] = [sliceOf(look, 'lip', x), sliceOf(look, 't', x)];
  const deep = seededBetween(TURF, tileHash(x, top));
  const bladesFrom = blades.sy + TILE - BLADES;

  context.clearRect(x, top - BLADES, 1, BLADES + drop);
  context.drawImage(
    blades.image,
    blades.sx,
    bladesFrom,
    1,
    BLADES,
    x,
    top - BLADES + drop,
    1,
    BLADES,
  );
  context.drawImage(turf.image, turf.sx, turf.sy, 1, deep, x, top + drop, 1, deep);
}

function haze(context, look, { x, top, width }) {
  context.save();
  context.globalCompositeOperation = 'source-atop';
  context.globalAlpha = HAZE;
  context.fillStyle = look.shading.backColor;
  context.fillRect(x, top - BLADES, width, BLADES + TURF[1]);
  context.restore();
}

function layRun(context, look, { x: from, top, width, drop, masses }) {
  for (let x = from; x < from + width; x++) {
    if (!isShut(masses, x, top)) {
      layColumn(context, look, { x, top, drop });
    }
  }

  haze(context, look, { x: from, top, width });
}

// the top of a back wall that stands open to the sky (`cap`), in a kit with `crests`: its blades
// and turf in the light, over the wall's shade, on a line that is nowhere straight for long
export function layCrest(context, looks, { back, masses, materials }) {
  if (!back.cap) {
    return;
  }

  for (const run of crestRuns(back)) {
    const look = looks[materialAt(materials, run.x)];
    if (look.shading.crests) {
      layRun(context, look, { ...run, top: back.top, masses });
    }
  }
}
