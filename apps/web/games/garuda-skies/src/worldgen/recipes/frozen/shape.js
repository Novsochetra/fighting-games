import { mix, smooth } from '../../../lib/scalar.js';
import { fractal, ridges } from '../../noise.js';
import { islets } from '../islets.js';
import { fjord, glacier, lake } from './courses.js';
import { glacierTop, underIce } from './glacier-shape.js';
import { SUMMITS } from './places.js';

const ISLES = { cells: 11, salt: 300, chance: 0.4, wide: [0.008, 0.017], tall: [90, 260] };
const SKERRIES = { cells: 29, salt: 900, chance: 0.16, wide: [0.002, 0.005], tall: [20, 60] };

// 0 where the land comes down to the water gently, 1 where it stands over it as a wall.
const wildness = (mapX, mapY) =>
  smooth(-0.16, 0.06, fractal(mapX, mapY, { period: 5, octaves: 2, salt: 611 }));

// No peak may touch the top of the space a ray looks through.
const eased = (height) => (height > 800 ? 800 + (height - 800) * 0.5 : height);

const shortest = (gap) => gap - Math.floor(gap + 0.5);

function summits(mapX, mapY) {
  let height = 0;

  for (const [x, y, radius, tall] of SUMMITS) {
    const gapX = shortest(mapX - x) / radius;
    const gapY = shortest(mapY - y) / radius;
    const near = Math.max(0, 1 - Math.sqrt(gapX * gapX + gapY * gapY));
    height += near * tall;
  }

  return height;
}

function mainland(mapX, mapY) {
  const wild = wildness(mapX, mapY);
  const bays = fractal(mapX, mapY, { period: 20, octaves: 3, salt: 29 }) * 230;
  const buttress = (ridges(mapX, mapY, { period: 44, octaves: 2, salt: 71 }) - 0.35) * 90;
  const inland = fjord('gap', mapX, mapY) - 45 + bays + buttress * wild;
  if (inland < 0) {
    return Math.max(-60, inland * 0.3);
  }

  const bendX = mapX + fractal(mapX, mapY, { period: 8, octaves: 3, salt: 11 }) * 0.03;
  const bendY = mapY + fractal(mapX, mapY, { period: 8, octaves: 3, salt: 97 }) * 0.03;
  const crest = ridges(bendX, bendY, { period: 7, octaves: 5, salt: 131 });
  const alpine = smooth(-0.16, 0.1, fractal(mapX, mapY, { period: 4, octaves: 2, salt: 521 }));
  const shelf = fractal(mapX, mapY, { period: 6, octaves: 2, salt: 171 });
  const wall = smooth(0, mix(420, 120, wild), inland) * mix(46, 230 + shelf * 260, wild);
  const range = smooth(mix(240, 40, wild), mix(1250, 900, wild), inland);

  const peak = summits(bendX, bendY) * (0.55 + crest * 0.9);

  return eased(wall + 2 + range * (150 - alpine * 90 + crest * mix(260, 1120, alpine) + peak));
}

function wornDown(height, floor, gap) {
  const out = Math.max(0, gap);

  return Math.min(height, floor + out * 0.35 + out * out * 0.002);
}

function islands(mapX, mapY) {
  const chip = { period: 40, octaves: 4 };
  const x = mapX + fractal(mapX, mapY, { ...chip, salt: 733 }) * 0.022;
  const y = mapY + fractal(mapX, mapY, { ...chip, salt: 757 }) * 0.022;
  const dome = Math.max(
    islets(x, y, { ...ISLES, floor: -400 }),
    islets(x, y, { ...SKERRIES, floor: -400 }),
  );

  return dome < 0 ? dome : dome * 0.6 + Math.min(dome * 1.4, 50);
}

export function outline(mapX, mapY) {
  const height = Math.max(mainland(mapX, mapY), islands(mapX, mapY));
  const lakeGap = lake('gap', mapX, mapY);
  if (lakeGap < 690) {
    const dug = wornDown(height, 3, lakeGap);

    return lakeGap < 0 ? Math.min(dug, lakeGap * 0.2) : dug;
  }

  const iceGap = glacier('gap', mapX, mapY);
  if (height < 0 || iceGap > 690) {
    return height;
  }

  const top = glacierTop(glacier('along', mapX, mapY), glacier('side', mapX, mapY));
  const floor = Math.min(top, height + 60);

  return iceGap < 0 ? floor : wornDown(height, floor, iceGap);
}

function bedded(height, tilt, share) {
  const bed = (height + tilt * 90) / 74;
  const floor = Math.floor(bed);
  const stair = (floor + smooth(0.4, 0.92, bed - floor)) * 74 - tilt * 90;

  return mix(height, stair, share * smooth(16, 60, height) * (1 - smooth(300, 480, height)));
}

function roughen({ mapX, mapY, height }) {
  const rugged = smooth(140, 420, height);
  const low = smooth(4, 40, height);
  const spurs = ridges(mapX, mapY, { period: 23, octaves: 3, salt: 201 }) - 0.35;
  const drifts = fractal(mapX, mapY, { period: 90, octaves: 3, salt: 7 });
  const beds = fractal(mapX, mapY, { period: 17, octaves: 2, salt: 443 });
  const jagged = mix(low * 24 + smooth(40, 110, height) * 62, 170, rugged);
  const rough = height + spurs * jagged + drifts * mix(12, 20, rugged);

  return bedded(rough, drifts, smooth(-0.04, 0.2, beds) * 0.85);
}

export function detail(spot) {
  return spot.height < -30 ? spot.height : underIce(spot, roughen(spot));
}

export function coast({ distance, height, mapX, mapY }) {
  if (distance > 70) {
    return height;
  }

  if (glacier('gap', mapX, mapY) < 0) {
    return distance < 5 ? 2.5 : Math.max(height, 44);
  }

  return Math.min(Math.max(height, 0.4), 1.2 + distance * 6);
}

export const seabed = ({ distance }) => -Math.min(60, 0.3 - distance * 0.12);
