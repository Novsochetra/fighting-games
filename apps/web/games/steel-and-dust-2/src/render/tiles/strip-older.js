import { EDGE } from '../../../../../packages/map/src/tile-grid.js';
import { autoCellOf, layCell } from './auto-cells.js';
import { insetBox } from './strip-cells.js';

const { up, right, down, left } = EDGE;

// the sides where each rim of a strip kit meets its own material
const CLOSED = {
  t: right | down | left,
  tl: right | down,
  tr: down | left,
  l: up | right | down,
  r: up | down | left,
  b: up | right | left,
  bl: up | right,
  br: up | left,
  capL: right,
  capM: right | left,
  capR: left,
};

// one piece of a strip kit as a cell of its own: its clear rim over a cell of the kit's fill
export function layFilled(context, atlas, { piece, variant, x, y }) {
  if (CLOSED[piece] !== undefined) {
    const fill = autoCellOf('c', variant);
    const box = insetBox(CLOSED[piece]);
    const { width, height } = box;
    const [fromX, fromY] = [fill.sx + box.left, fill.sy + box.top];
    context.drawImage(atlas, fromX, fromY, width, height, x + box.left, y + box.top, width, height);
  }

  layCell(context, atlas, { piece, variant, x, y });
}
