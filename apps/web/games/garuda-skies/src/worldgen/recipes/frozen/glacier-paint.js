import { LAND } from '../../../art/worlds/frozen.js';
import { smooth } from '../../../lib/scalar.js';
import { noise } from '../../noise.js';
import { blend } from '../tint.js';
import { glacier } from './courses.js';
import { crackedness, crevasse } from './glacier-shape.js';

const { ice, moraine } = LAND;

function wallColor({ mapX, mapY, height }) {
  const band = noise(mapX * 60, mapY * 60 + height / 9, 256, 19);
  const deep = blend(ice.deep, ice.blue, smooth(4, 46, height));

  return band > 0.1 ? blend(deep, ice.pale, 0.5) : deep;
}

function morainesAt({ mapX, mapY }, side) {
  const waver = noise(mapX * 40, mapY * 40, 40, 23) * 0.12;
  const nearest = Math.min(Math.abs(side + waver - 0.34), Math.abs(side + waver + 0.42));

  return Math.max(1 - smooth(0.02, 0.07, nearest), smooth(0.86, 0.98, Math.abs(side)));
}

export function glacierColor(spot) {
  if (spot.slope > 1.6) {
    return wallColor(spot);
  }

  const along = glacier('along', spot.mapX, spot.mapY);
  const side = glacier('side', spot.mapX, spot.mapY);
  const crack = crevasse(spot, along, side);
  const gape = Math.abs(crack - Math.floor(crack) - 0.5) * 2;
  const open = smooth(0.55, 0.9, gape) * (0.25 + crackedness(spot, along) * 0.75);
  const top = blend(blend(ice.pale, LAND.snow, smooth(900, 2600, along)), ice.blue, open);

  return blend(top, moraine, morainesAt(spot, side) * 0.6);
}
