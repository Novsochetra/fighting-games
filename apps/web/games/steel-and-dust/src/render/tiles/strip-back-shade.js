import { materialAt } from './auto-grid.js';
import { TILE } from './tile-cells.js';

// a back wall is laid over with its kit's tone for it (`backShade`, or this much), and one in a
// hollow is in the shade besides, as nobody ever stands before it
const BACK_SHADE = 0.3;
const HOLLOW_SHADE = 0.55;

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

export function shadeWalls(context, looks, spec) {
  eachColumn(context, looks, spec, ({ x, shading, isOver }) => {
    context.fillStyle = shading.backColor;
    context.globalAlpha = shading.backShade ?? BACK_SHADE;
    context.fillRect(x, 0, TILE, spec.height);

    context.fillStyle = shading.color;
    context.globalAlpha = HOLLOW_SHADE;
    spec.hollows
      .filter(isOver)
      .forEach(({ bottom, floor }) => context.fillRect(x, bottom, TILE, floor - bottom));
  });
}

function shadeUnder(context, x, underside) {
  for (let down = 0; down < CAST; down += BAND) {
    context.globalAlpha = CAST_SHADE * (1 - down / CAST);
    context.fillRect(x, underside + down, TILE, BAND);
  }
}

export function castShade(context, looks, spec) {
  eachColumn(context, looks, spec, ({ x, isOver }) => {
    const over = [...spec.masses, ...spec.hollows].filter(isOver);
    const undersides = new Set(over.map(({ bottom }) => bottom));
    undersides.forEach((underside) => shadeUnder(context, x, underside));
  });
}
