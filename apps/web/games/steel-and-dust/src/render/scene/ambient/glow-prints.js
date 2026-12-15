import { drawFx } from './fx-sprite.js';

// remembered by the picture alone, so the footprints never touch the fight
const printsOf = new WeakMap();

export function laidPrints(fighter, { tick, every, keep }) {
  const prints = (printsOf.get(fighter) ?? []).filter((print) => tick - print.tick < keep);
  const last = prints[prints.length - 1];
  if (!last || tick - last.tick >= every) {
    prints.push({ x: Math.round(fighter.x), y: fighter.y, tick });
  }

  printsOf.set(fighter, prints);

  return prints;
}

export function drawPrints(painter, { fighter, trail, tick, game, sprites, look }) {
  const image = sprites?.[trail.sprite]?.image;
  for (const print of laidPrints(fighter, { tick, ...trail })) {
    const alpha = look.alpha * (1 - (tick - print.tick) / trail.keep);
    const x = print.x - game.camera.x - (image?.width ?? 0) / 2;
    drawFx(painter, sprites, trail.sprite, { ...look, x, y: print.y - 3, alpha });
  }
}
