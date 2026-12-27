import { DRY_LAKE_WADE_COLORS } from '../../../art/dry-lake-colors.js';
import { WADE_COLORS } from '../../../art/lake-colors.js';
import { VIEW_WIDTH } from '../../../config.js';
import { BOAT_KINDS } from '../../../data/boats.js';
import { drawDevilRings } from './devil-rings.js';
import { drawLaps, drawTipLaps } from './leg-laps.js';
import { legsOf } from './leg-places.js';
import { drawLikeness, drawPush, drawRing, drawTread, drawWake } from './water-marks.js';
import { drawWetLegs } from './wet-legs.js';

// a pool that is not green names the colours its water shows, and the picture of what it laps round a leg with
const WADES = { dryLake: { colors: DRY_LAKE_WADE_COLORS, laps: 'leg-laps' } };
const GREEN = { colors: WADE_COLORS };

function drawLeg(water, { leg, wide, cameraX, tick }) {
  const [x, ring] = [leg.x - cameraX, leg.ring - cameraX];
  drawLikeness(water, { x, wide, tick });
  drawRing(water, { x: ring, wide, age: leg.age });
  if (!leg.isDown) {
    drawPush(water, { x, wide });
  } else if (!leg.stands) {
    drawTread(water, { x: ring, wide, age: leg.age });
  }
}

const isNear = (boat, { left, right }, cameraX) =>
  boat.x + boat.width > cameraX + left - 20 && boat.x < cameraX + right + 20;

function drawWader(water, { boat, cameraX, tick }) {
  const { gait } = BOAT_KINDS[boat.kind];
  const legs = legsOf(boat, gait, tick);
  if (boat.moving) {
    drawWake(water, { x: Math.min(...legs.map(({ x }) => x)) - cameraX, tick });
  }

  legs.forEach((leg, number) => {
    drawLaps(water, { x: leg.x - cameraX, number, tick });
    drawLeg(water, { leg, wide: gait.wide, cameraX, tick });
  });
  drawTipLaps(water, { boat, cameraX, tick });
}

const wadesThrough = ({ kind, dry, state }) =>
  dry && state !== 'tipped' && Boolean(BOAT_KINDS[kind].gait?.wide);

function drawPool(water, { waders, devils, view }) {
  for (const boat of waders.filter((one) => isNear(one, water.pool, view.cameraX))) {
    drawWetLegs(water, { boat, ...view });
    drawWader(water, { boat, ...view });
  }

  drawDevilRings(water, { devils, ...view });
}

// the marks of whoever wades the pools a layer of water is painted over (`pools`: [from, to, row] in the zone's offsets, and
// the name of its colours if it has its own), laid on that water as it is drawn, so what stands before the water stands before them too
export function drawWading(context, pools, { zone, cameraX, tick, game, fx }) {
  const waders = (game.boats ?? []).filter(wadesThrough);
  const devils = game.lakeRaid?.devils ?? [];
  for (const [from, to, row, wade] of pools) {
    const [left, right] = [from, to].map((at) => Math.round(zone.left + at - cameraX));
    if (right > 0 && left < VIEW_WIDTH) {
      const { colors, laps } = WADES[wade] ?? GREEN;
      const water = { context, pool: { left, right, row }, colors, laps: fx?.[laps]?.image };
      drawPool(water, { waders, devils, view: { cameraX, tick, fx } });
    }
  }
}
