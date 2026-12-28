import { TILE } from './tile-cells.js';

// a hollow's back wall goes on this far behind the ground at both its ends (strip-backs.js), as the
// ground's own edge is ragged; a `snug` kit shades and paints the wall there too, so no pale slit
// stands beside a pier
const TUCK = TILE / 2;

const covers = ({ from, to }, x) => x >= from && x < to;

// the strips past both ends of each hollow that no other hollow opens
export const tucksOf = (hollows) =>
  hollows.flatMap((hollow) =>
    [hollow.from - TUCK, hollow.to]
      .filter((x) => !hollows.some((other) => covers(other, x)))
      .map((x) => ({ x, width: TUCK, hollow })),
  );

const lookAt = (looks, materialAt, { x, width }) => looks[materialAt(x + width / 2)];

export function shadeTucks(context, { looks, hollows, materialAt }, shade) {
  const snug = tucksOf(hollows)
    .map((tuck) => ({ tuck, shading: lookAt(looks, materialAt, tuck).shading }))
    .filter(({ shading }) => shading.snug);
  if (!snug.length) {
    return;
  }

  context.save();
  context.globalCompositeOperation = 'source-atop';
  for (const { tuck, shading } of snug) {
    context.fillStyle = shading.color;
    shade(tuck);
  }

  context.restore();
}

// a painted wall laid on the stones of a snug kit alone: as far as they go behind the ground, and
// never past their own worn edge in the open
export function laySnugTexture(context, image, { from, to, top, bottom }) {
  const height = Math.min(image.height, bottom - top);
  const sy = image.height - height;

  context.save();
  context.globalCompositeOperation = 'source-atop';
  for (let x = from - image.width; x < to + TUCK; x += image.width) {
    const left = Math.max(x, from - TUCK);
    const width = Math.min(x + image.width, to + TUCK) - left;
    context.drawImage(image, left - x, sy, width, height, left, bottom - height, width, height);
  }

  context.restore();
}
