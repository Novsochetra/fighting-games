import { LAND } from '../../../art/worlds/frozen.js';
import { smooth } from '../../../lib/scalar.js';
import { fractal, noise } from '../../noise.js';
import { blend } from '../tint.js';
import { glacier, lake } from './courses.js';
import { plateReader } from './plates.js';

const { floe, floeRim, lakeIce, lakeCrack } = LAND;
const LAYERS = [
  { plates: plateReader(118, 17), need: 0.55, more: 2, gap: 0.04, rim: 0.09 },
  { plates: plateReader(190, 23), need: 0.36, more: 1.5, gap: 0.07, rim: 0.14 },
  { plates: plateReader(420, 29), need: 0.1, more: 0.85, gap: 0.1, rim: 0.29 },
];
const NOTHING = { edge: 0, chance: 1, tone: 0 };
const crackAt = plateReader(72, 31);

function crowding({ mapX, mapY, shore }) {
  const drift = fractal(mapX, mapY, { period: 11, octaves: 3, salt: 713 });
  const jam = 1 - smooth(120, 950, glacier('gap', mapX, mapY) + 60);
  const girdle = 1 - smooth(20, 90, -shore);

  return 0.26 + drift * 1.55 + jam * 0.56 + girdle * 0.12;
}

function iceTone(edge, tone, grit) {
  if (edge < 0) {
    return edge < -0.045 ? floeRim[0] : floeRim[1];
  }

  return blend(floe[0], floe[tone + grit * 0.5 > 0.45 ? 2 : 1], 0.55 + tone * 0.45);
}

function frozenLake({ mapX, mapY, shore }, gap) {
  const { edge, tone } = crackAt(mapX, mapY);
  const blown = fractal(mapX, mapY, { period: 46, octaves: 3, salt: 41 });
  const snow = smooth(0.02, 0.2, blown + smooth(-40, 0, Math.max(shore, gap)) * 0.24);
  const clear = blend(lakeIce[0], lakeIce[1], tone * 0.7 + blown);
  const split = edge < 0.012 + Math.max(0, blown + 0.12) * 0.07 ? lakeCrack : clear;

  return blend(split, floe[1], snow);
}

export function floating(spot) {
  const { mapX, mapY } = spot;
  const lakeGap = lake('gap', mapX, mapY);
  if (lakeGap < 60) {
    return frozenLake(spot, lakeGap);
  }

  const crowd = crowding(spot);
  if (crowd < 0.1) {
    return null;
  }

  const grit = noise(mapX * 512, mapY * 512, 512, 3);
  for (const { plates, need, more, gap, rim } of LAYERS) {
    const share = (crowd - need) * more;
    const { edge, chance, tone } = share > 0 ? plates(mapX, mapY) : NOTHING;
    const inner = edge - gap - grit * 0.05;
    if (chance < share && inner > 0) {
      return iceTone(inner - rim, tone, grit);
    }
  }

  return null;
}
