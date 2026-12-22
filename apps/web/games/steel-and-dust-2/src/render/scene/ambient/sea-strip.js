import { VIEW_WIDTH } from '../../../config.js';
import { bossTurned } from '../../../sim/brains/enemy/boss-kit.js';
import { drawFx } from './fx-sprite.js';

export function seaTiles({ from, to, cameraX, width, shift }) {
  const left = Math.max(from, cameraX);
  const right = Math.min(to, cameraX + VIEW_WIDTH);
  if (right <= left || width <= 0) {
    return [];
  }

  const base = from + shift - width;
  const tiles = [];
  for (let x = base + Math.floor((left - base) / width) * width; x < right; x += width) {
    const clipLeft = Math.max(x, left);
    const clipRight = Math.min(x + width, right);
    tiles.push({ x, clipLeft: clipLeft - cameraX, clipWidth: clipRight - clipLeft });
  }

  return tiles;
}

export function surfaceAt({ surface, swash }, tick) {
  if (!swash) {
    return surface;
  }

  const swing = Math.round(swash.reach * Math.sin((tick / swash.period) * Math.PI * 2));

  return surface - (swash.rise ?? 0) + swing;
}

const swashOf = (effect, game) =>
  effect.turnSwash && bossTurned(game?.boss) ? { ...effect, swash: effect.turnSwash } : effect;

export function shoreAt(shore, row) {
  const below = shore.findIndex(([, y]) => y >= row);
  if (below <= 0) {
    return shore[below < 0 ? shore.length - 1 : 0][0];
  }

  const [[x0, y0], [x1, y1]] = [shore[below - 1], shore[below]];

  return x0 + ((x1 - x0) * (row - y0)) / (y1 - y0);
}

// a strip that comes in against a slope of sand starts along the slope's face, so the water rises
// and falls on the sand and never stands over it above the waterline
function clipShore(context, { shore, cameraX, surface, bottom }) {
  const right = VIEW_WIDTH + 1;
  const points = [
    [shoreAt(shore, surface), surface],
    ...shore.filter(([, y]) => y > surface && y < bottom),
    [shoreAt(shore, bottom), bottom],
  ];

  context.beginPath();
  points.forEach(([x, y]) => context.lineTo(x - cameraX, y));
  context.lineTo(right, bottom);
  context.lineTo(right, surface);
  context.closePath();
  context.clip();
}

function drawTiles(painter, { effect, tiles, surface, height, cameraX, sprites }) {
  const { context } = painter;
  for (const tile of tiles) {
    context.save();
    context.beginPath();
    context.rect(tile.clipLeft, surface, tile.clipWidth, height);
    context.clip();
    const box = { x: tile.x - cameraX, y: surface, blend: 'source-over' };
    drawFx(painter, sprites, effect.sprite, { ...box, alpha: effect.alpha ?? 1 });
    context.restore();
  }
}

// what a thing the hero fells gives back in the water: one strip while it stands, another once it is down
export function givenBack({ topple }, game) {
  if (!topple) {
    return true;
  }

  const down = game?.topples?.some(({ look, state }) => look === topple.look && state === 'down');

  return Boolean(down) === topple.down;
}

export function drawSeaStrip(painter, { effect, tick, cameraX, sprites, game }) {
  if (!givenBack(effect, game)) {
    return;
  }

  const image = sprites?.[effect.sprite]?.image;
  const width = image?.width ?? 0;
  const height = image?.height ?? 0;
  const shift = Math.round(tick * (effect.drift ?? 0)) % Math.max(1, width);
  const tiles = seaTiles({ from: effect.from, to: effect.to, cameraX, width, shift });
  const surface = surfaceAt(swashOf(effect, game), tick);

  painter.context.save();
  if (effect.shore) {
    const bottom = surface + height;
    clipShore(painter.context, { shore: effect.shore, cameraX, surface, bottom });
  }

  drawTiles(painter, { effect, tiles, surface, height, cameraX, sprites });
  painter.context.restore();
}
