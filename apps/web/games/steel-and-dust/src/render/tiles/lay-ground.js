import { drawBlockGround } from './block-ground.js';
import { TILE } from './tile-cells.js';
import { drawTileGround } from './tile-ground.js';
import { drawMass } from './tile-masses.js';

export function layGround(context, { stretch, terrain, masses, shading }) {
  const { from, to, kit, block, cap } = stretch;
  if (block) {
    drawBlockGround(context, block, { terrain, masses, from, to, shading, cap });

    return;
  }

  const columns = { fromColumn: Math.floor(from / TILE), toColumn: Math.ceil(to / TILE) };
  drawTileGround(context, kit, { terrain, ...columns, shading });
  masses.forEach((mass) => drawMass(context, kit, mass));
}
