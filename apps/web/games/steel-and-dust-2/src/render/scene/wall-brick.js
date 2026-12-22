import { MORTAR } from '../tiles/block-sheet.js';

const wrap = (value, size) => ((value % size) + size) % size;

// a ceiling is deep ground, laid at its kit's fullest shade, so its brick is too
const shadeOf = (kit, kitShades) => ({
  color: kitShades[kit.shading.shade],
  alpha: kit.shading.depthMax ?? 0,
});

export const isOfTheWall = (block) => !block.stays && !block.propped;

// a stone that shatters out of a ceiling laid from a kit whose block tile names its bricks
// (`bricks`: how wide one is, how tall its course, and where each course's joints start) is the
// brick of that ceiling's lowest course over it, cut from the tile where the wall shows it, so it
// hangs as a part of the wall and leaves a gap where it was
export function wallBrickOf(kit, block, kitShades = {}) {
  const bricks = kit?.shading?.bricks;
  const tile = kit?.block?.ready ? kit.block.image : null;
  if (!bricks || !tile || !isOfTheWall(block)) {
    return null;
  }

  const { width, course, shifts } = bricks;
  const top = Math.floor((block.ceiling - 1) / course) * course;
  const shift = shifts[wrap(top, tile.height) / course];
  const left = shift + Math.floor((block.x - shift) / width) * width;

  const shade = shadeOf(kit, kitShades);

  return { tile, left, top, width: width + 1, height: block.ceiling - top, shade };
}

// the tile repeats across the world, so a brick on its edge is drawn from its two ends
function drawRegion(context, brick, { x, y }) {
  const { tile, left, top, width, height } = brick;
  const sourceY = wrap(top, tile.height);
  for (let drawn = 0; drawn < width;) {
    const sourceX = wrap(left + drawn, tile.width);
    const part = Math.min(width - drawn, tile.width - sourceX);
    context.drawImage(tile, sourceX, sourceY, part, height, x + drawn, y, part, height);
    drawn += part;
  }
}

export function drawWallBrick(context, brick, { dx, dy }) {
  const { tile, left, top, width, height, shade } = brick;
  drawRegion(context, brick, { x: left + dx, y: top + dy });

  if (shade.color && shade.alpha) {
    context.save();
    context.globalAlpha = shade.alpha;
    context.fillStyle = shade.color;
    context.fillRect(left + dx, top + dy, width, height);
    context.restore();
  }

  const [mortarX, mortarY] = MORTAR;
  context.drawImage(tile, mortarX, mortarY, 1, 1, left + dx, top + dy + height, width, 1);
}

// the hole a brick leaves runs between the joints round it, and through the wall's bottom line under it
export const holeOf = ({ left, top, width, height }) => ({
  x: left + 1,
  y: top + 1,
  width: width - 2,
  height,
});
