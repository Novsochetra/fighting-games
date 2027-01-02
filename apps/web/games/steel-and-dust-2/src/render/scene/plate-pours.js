import { fallSlices } from './ambient/falling-water.js';

// pixels a tick, and how far on one strip is from the last: on one beat they would show as one line
// going down the whole fall
const PACES = [0.7, 0.95, 0.8];
const APART = 37;

// the water painted in a zone's far plate runs (`pours`: strips of its picture with nothing but water
// in them, [left, top, width, height]): each strip's own paint goes round within it for ever
export function drawPours(context, { image, offsetY = 0, pours = [] }, { x, tick = 0 }) {
  pours.forEach(([left, top, width, height], index) => {
    const run = Math.floor(tick * PACES[index % PACES.length]) + index * APART;
    for (const { y, sourceY, rows } of fallSlices({ top, foot: top + height, height, run })) {
      const from = [left, top + sourceY, width, rows];
      context.drawImage(image, ...from, x + left, offsetY + y, width, rows);
    }
  });
}
