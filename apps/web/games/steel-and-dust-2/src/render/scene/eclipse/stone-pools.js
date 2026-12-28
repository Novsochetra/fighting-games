import { poolPicture } from './light-pools.js';

// a lamp's light lies on what stands there, not on the air: its pool is cut once to the stone, the back walls and
// the still things of the stretch it hangs in, and to the decks near it
function cutPool(eclipse, lamp, { stone, decks }) {
  const pool = poolPicture(eclipse, lamp);
  const canvas = eclipse.createCanvas(pool.width, pool.height);
  const context = canvas.getContext('2d');
  const [left, top] = [lamp.x - (pool.width >> 1), lamp.y - (pool.height >> 1)];

  context.drawImage(stone.canvas, stone.from - left, -top);
  for (const deck of decks) {
    context.drawImage(deck.picture, deck.left - left, deck.top - top);
  }

  context.globalCompositeOperation = 'source-in';
  context.drawImage(pool, 0, 0);

  return canvas;
}

// kept as long as the stretch it is cut to
export function stonePool(eclipse, lamp, masks) {
  const { stone } = masks;
  if (!eclipse.cut.has(stone)) {
    eclipse.cut.set(stone, new Map());
  }

  const cut = eclipse.cut.get(stone);
  const id = `${lamp.x},${lamp.y},${lamp.radius},${lamp.color}`;
  if (!cut.has(id)) {
    cut.set(id, cutPool(eclipse, lamp, masks));
  }

  return cut.get(id);
}
