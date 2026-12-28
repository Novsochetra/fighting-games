import { materialAt } from './auto-grid.js';
import { shadeTucks } from './strip-snug.js';
import { TILE } from './tile-cells.js';

// a back wall is laid over with its kit's tone for it (`backShade`, or this much), and one in a
// hollow is in the shade besides, as nobody ever stands before it
const BACK_SHADE = 0.3;
const HOLLOW_SHADE = 0.55;

// beside the ground a wall goes on this far behind it, as the ground's own edge is ragged
export const TUCK = 8;

// under each thing that stands over it the wall is darker still, easing out over this many rows
const CAST = 28;
const CAST_SHADE = 0.42;
const BAND = 2;

// each column of the walls in its own kit's shade, on what is painted there already
function eachColumn(context, looks, { fromColumn, toColumn, materials }, shade) {
  context.save();
  context.globalCompositeOperation = 'source-atop';
  for (let column = fromColumn; column < toColumn; column++) {
    const x = column * TILE;
    const middle = x + TILE / 2;
    const { shading } = looks[materialAt(materials, middle)];
    context.fillStyle = shading.color;
    shade({ x, shading, isOver: ({ from, to }) => middle >= from && middle < to });
  }

  context.restore();
}

// a kit with `tuckedShade`: the shade of a hollow behind the ends of the ground over it and at its two
// sides, down to where the hollow beside it begins
function shadeTucked(context, { x, hollows }, { bottom, floor }) {
  const top = bottom - TUCK;
  context.fillRect(x, top, TILE, TUCK);

  for (const [strip, beside] of [
    [x - TUCK, x - TILE / 2],
    [x + TILE, x + TILE * 1.5],
  ]) {
    const next = hollows.find(({ from, to }) => beside >= from && beside < to);
    const end = next ? Math.min(floor, next.bottom - TUCK) : floor;
    if (end > top) {
      context.fillRect(strip, top, TUCK, end - top);
    }
  }
}

const tucksIn = (looks, { hollows, materials }) => ({
  looks,
  hollows,
  materialAt: (x) => materialAt(materials, x),
});

export function shadeWalls(context, looks, spec) {
  eachColumn(context, looks, spec, ({ x, shading, isOver }) => {
    context.fillStyle = shading.backColor;
    context.globalAlpha = shading.backShade ?? BACK_SHADE;
    context.fillRect(x, 0, TILE, spec.height);

    context.fillStyle = shading.color;
    context.globalAlpha = HOLLOW_SHADE;
    spec.hollows.filter(isOver).forEach((hollow) => {
      context.fillRect(x, hollow.bottom, TILE, hollow.floor - hollow.bottom);
      if (shading.tuckedShade) {
        shadeTucked(context, { x, hollows: spec.hollows }, hollow);
      }
    });
  });

  shadeTucks(context, tucksIn(looks, spec), ({ x, width, hollow }) => {
    context.globalAlpha = HOLLOW_SHADE;
    context.fillRect(x, hollow.bottom, width, hollow.floor - hollow.bottom);
  });
}

function shadeUnder(context, x, underside, width = TILE) {
  for (let down = 0; down < CAST; down += BAND) {
    context.globalAlpha = CAST_SHADE * (1 - down / CAST);
    context.fillRect(x, underside + down, width, BAND);
  }
}

export function castShade(context, looks, spec) {
  eachColumn(context, looks, spec, ({ x, isOver }) => {
    const over = [...spec.masses, ...spec.hollows].filter(isOver);
    const undersides = new Set(over.map(({ bottom }) => bottom));
    undersides.forEach((underside) => shadeUnder(context, x, underside));
  });

  shadeTucks(context, tucksIn(looks, spec), ({ x, width, hollow }) =>
    shadeUnder(context, x, hollow.bottom, width),
  );
}
