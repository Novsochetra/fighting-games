import { LAND } from '../../../art/worlds/frozen.js';
import { smooth } from '../../../lib/scalar.js';
import { fractal, noise } from '../../noise.js';
import { blend, crownColor } from '../tint.js';
import { glacier } from './courses.js';
import { glacierColor } from './glacier-paint.js';
import { SPECIES, woodland } from './plants.js';

const { crowns } = LAND;
const CROWN_RAMPS = {
  [SPECIES.pine]: [crowns.pine, 24],
  [SPECIES.frosted]: [crowns.frosted, 22],
};

// Brighter than white can be: flat snow is painted darker than this, and only crests reach white.
const BRIGHT = 1.13;

function snowColor({ mapX, mapY }, speckle) {
  const drift = fractal(mapX, mapY, { period: 70, octaves: 2, salt: 211 });
  const share = drift + speckle * 0.12 > 0.06 ? smooth(0.06, 0.26, drift) : 0;

  return blend(LAND.snow, LAND.snowDrift, share).map((value) => value * BRIGHT);
}

const gulliesAt = ({ mapX, mapY }) => noise(mapX * 146, mapY * 146, 146, 137);

// A rock face is painted from above, so what follows the place alone runs down it as gullies (here
// and there one holds a frozen waterfall); what follows the height too runs round it as ledges.
function rockColor(spot, speckle) {
  const { mapX, mapY, height, slope } = spot;
  if (slope > 1.7 && height < 330 && gulliesAt(spot) > 0.44) {
    return blend(LAND.ice.pale, LAND.snow, smooth(-0.3, 0.3, speckle));
  }

  const ledges = noise(mapX * 60, mapY * 60 + height / 34, 256, 9);
  const cracks = noise(mapX * 260, mapY * 260, 260, 63);
  const tone = ledges * 0.7 + cracks * 1.1 + speckle * 0.4;

  return tone > 0
    ? blend(LAND.rock, LAND.rockPale, Math.min(1, tone * 1.6))
    : blend(LAND.rock, LAND.rockDark, Math.min(1, -tone * 2.2));
}

function floorColor(spot, speckle) {
  const snow = snowColor(spot, speckle);
  const wood = spot.height < 300 && spot.slope < 1.4 ? woodland(spot) : 0;

  return wood > 0.5
    ? blend(snow, LAND.brush, smooth(0.5, 0.95, wood + speckle * 0.5) * 0.86)
    : snow;
}

function bareness(spot, speckle) {
  const { mapX, mapY, height, slope, shore } = spot;
  const high = smooth(180, 520, height);
  const ledge = noise(mapX * 90, mapY * 90 + height / 23, 256, 77);
  const washed = 1 - smooth(8, 26, shore + speckle * 18);
  const held =
    Math.max(0, gulliesAt(spot) - 0.05) * (0.9 + high * 0.9) + ledge * (0.2 + high * 0.45);
  const steep = slope * (1 - held) + speckle * 0.25 + washed * 0.7;
  const limit = 0.86 + high * 0.74;

  return smooth(limit, limit + 0.16, steep);
}

function openGround(spot) {
  const speckle = noise(spot.mapX * 512, spot.mapY * 512, 512, 3);
  const bare = bareness(spot, speckle);
  if (bare > 0.98) {
    return rockColor(spot, speckle);
  }

  const snow = floorColor(spot, speckle);

  return bare > 0.02 ? blend(snow, rockColor(spot, speckle), bare) : snow;
}

export function land(spot) {
  if (spot.kind) {
    const [ramp, tall] = CROWN_RAMPS[spot.kind];

    return crownColor(ramp, spot, tall);
  }

  return glacier('gap', spot.mapX, spot.mapY) < 4 ? glacierColor(spot) : openGround(spot);
}
