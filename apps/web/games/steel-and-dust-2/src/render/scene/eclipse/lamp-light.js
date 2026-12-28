import { drawPool } from './light-pools.js';
import { stonePool } from './stone-pools.js';

// in the open air a lamp shows only a small soft ring of itself; its pool lies on stone and walls
const HALO = { reach: 0.62, cover: 0.45 };
const BODY = { radius: 22, fall: 'air', cover: 0.4 };
const CHEST = 18;
const FLAT = 0.42;

// a pool is cut to the road's own stone, and a wall of the scene (`wall`) is none of it
function drawOnStone(context, eclipse, { lamp, color, alpha, drop = 0, ...shape }) {
  const { x, stone, wall, worldX } = lamp;
  const y = lamp.y + drop;
  if (wall || !stone) {
    drawPool(context, eclipse, { x, y, color, alpha: wall ? alpha : 0, ...shape });

    return;
  }

  const own = { x: worldX, y: lamp.worldY + drop, color, ...shape };
  const cut = stonePool(eclipse, own, lamp);
  context.globalAlpha = Math.min(1, alpha);
  context.drawImage(cut, x - (cut.width >> 1), y - (cut.height >> 1));
}

export function drawLamp(context, eclipse, { lamp, color, alpha, people }) {
  const { x, y, radius, floor } = lamp;
  drawOnStone(context, eclipse, { lamp, color, alpha, radius });
  if (floor) {
    drawOnStone(context, eclipse, { lamp, color, alpha, ...floor, flat: FLAT });
  }

  const halo = { radius: Math.round(radius * HALO.reach), fall: 'air', color };
  drawPool(context, eclipse, { x, y, ...halo, alpha: alpha * HALO.cover });

  for (const body of people) {
    const near = 1 - Math.hypot(body.x - x, body.y - CHEST - y) / (radius * 1.5);
    const { cover, ...soft } = BODY;
    const spot = { x: body.x, y: body.y - CHEST };
    drawPool(context, eclipse, { ...spot, ...soft, color, alpha: alpha * near * cover });
  }
}
