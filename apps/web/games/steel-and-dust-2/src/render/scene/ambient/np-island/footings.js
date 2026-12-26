import { drawFx } from '../fx-sprite.js';

const isBrought = ({ kind, comes }) => kind === 'falseNagaSlab' && comes;

function stonesOf(game, from) {
  const laid = game.terrain.platforms.filter(({ x }) => x >= from);

  return [
    ...game.projectiles.filter(isBrought),
    ...laid.map(({ x, y, width }) => ({ x: x + width / 2, y, isLaid: true })),
  ];
}

// the short piers those stones stand on, a longer one where the pool is deeper: they come up under them.
// A stone once laid is drawn here as well, as what grows in the pool lies over the road's decks
export function drawFootings(painter, { effect, game, cameraX, zoneLeft = 0, sprites }) {
  if (!game) {
    return;
  }

  const { frames, stones, pool, under } = effect;
  const [left, middle] = pool.map((offset) => zoneLeft + offset);
  const lay = (name, x, y) => {
    const wide = sprites?.[name]?.image?.width ?? 0;
    const at = { x: Math.round(x - zoneLeft - cameraX) - (wide >> 1), y: Math.round(y) };
    drawFx(painter, sprites, name, { ...at, blend: 'source-over' });
  };

  for (const { x, y, isLaid } of stonesOf(game, left)) {
    const i = x < middle ? 0 : 1;
    lay(frames[i], x, y + under);
    if (isLaid) {
      lay(stones[i], x, y);
    }
  }
}
