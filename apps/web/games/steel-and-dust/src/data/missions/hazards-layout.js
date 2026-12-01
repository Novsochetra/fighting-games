import { layoutConveyors } from '../conveyors.js';
import { FALLING_PLANKS } from '../lake-hazards.js';
import { groundAt } from './terrain.js';

// a zone's `kegs`, `trees` and the like are offsets from its left wall, like its platforms', each
// standing on the road
export function layoutOnRoad(zoneSpecs, zones, { terrain, key }) {
  return zoneSpecs.flatMap((spec, index) =>
    (spec[key] ?? []).map((offset) => {
      const x = zones[index].left + offset;

      return { x, y: groundAt(terrain, x) };
    }),
  );
}

// a zone's `breakables` are [offset, kind]; its `fallingPlanks` are the middles of gaps they
// bridge, flush with the bank beside the gap
function layoutLakeProps(zoneSpecs, zones, terrain) {
  const at = (index, offset) => zones[index].left + offset;
  const bankBeside = (x) => groundAt(terrain, x - FALLING_PLANKS.width / 2 - 1);

  return {
    breakables: zoneSpecs.flatMap((spec, index) =>
      (spec.breakables ?? []).map(([offset, kind]) => ({
        x: at(index, offset),
        y: groundAt(terrain, at(index, offset)),
        kind,
      })),
    ),
    fences: layoutOnRoad(zoneSpecs, zones, { terrain, key: 'fences' }),
    fallingPlanks: zoneSpecs.flatMap((spec, index) =>
      (spec.fallingPlanks ?? []).map((offset) => ({
        x: at(index, offset),
        y: bankBeside(at(index, offset)),
      })),
    ),
  };
}

// every road hazard a mission's zones place, by the key the zones list them under
export function layoutRoadProps(zoneSpecs, zones, terrain) {
  const onRoad = (key) => layoutOnRoad(zoneSpecs, zones, { terrain, key });

  return {
    kegs: onRoad('kegs'),
    trees: onRoad('trees'),
    campfires: onRoad('campfires'),
    hammers: onRoad('hammers'),
    conveyors: layoutConveyors(zoneSpecs, zones, terrain),
    spikeTraps: onRoad('spikeTraps'),
    boulders: onRoad('boulders'),
    quicksand: onRoad('quicksand'),
    vents: onRoad('vents'),
    slabs: onRoad('slabs'),
    towers: onRoad('towers'),
    nests: onRoad('nests'),
    ...layoutLakeProps(zoneSpecs, zones, terrain),
  };
}
