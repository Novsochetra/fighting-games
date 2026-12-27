import { GROUND_Y } from '../../config.js';
import { FALLING_PLANKS } from '../lake-hazards.js';
import { groundAt } from './terrain.js';

const { width } = FALLING_PLANKS;

// planks set end to end at a height of their own are one bridge: each knows its place in it, as it
// is drawn as one and comes down one after another
function placedInBridges(planks) {
  const placed = [];
  for (const plank of planks) {
    const before = placed.find((one) => one.x === plank.x - width && one.y === plank.y);
    placed.push({ ...plank, place: before ? before.place + 1 : 0 });
  }

  return placed;
}

// a zone's `fallingPlanks` are the middles of gaps they bridge, flush with the bank beside the gap,
// or [middle, rise] at that height over the road, written from the near end on, or [middle, rise,
// width, look] for a loose stretch between two decks, itself one to leap up onto (`roof`), drawn as
// another of its mission's `lakeProps` looks than its planks if it names one (`slab`, a roof's)
export function layoutFallingPlanks(zoneSpecs, zones, terrain) {
  return zoneSpecs.flatMap((spec, index) => {
    const planks = spec.fallingPlanks ?? [];
    const { left } = zones[index];
    const flush = planks
      .filter((plank) => typeof plank === 'number')
      .map((offset) => ({
        x: left + offset,
        y: groundAt(terrain, left + offset - width / 2 - 1),
      }));
    const raised = planks.filter(Array.isArray).map(([offset, rise, own, look]) => ({
      x: left + offset,
      y: GROUND_Y - rise,
      ...(own && { width: own, roof: true }),
      ...(look && { look }),
    }));

    return [...flush, ...placedInBridges(raised)];
  });
}
