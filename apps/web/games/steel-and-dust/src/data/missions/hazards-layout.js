import { layoutConveyors } from '../conveyors.js';
import { FALLING_PLANKS } from '../lake-hazards.js';
import { layoutCovers } from './covers-layout.js';
import { layoutCrumbles } from './crumbles-layout.js';
import { layoutOilFires } from './oil-fires-layout.js';
import {
  layoutFallingBlocks,
  layoutRootStrikes,
  layoutTimberProps,
} from './root-hazards-layout.js';
import { groundAt, highestSurfaceAt } from './terrain.js';

// a zone's `kegs`, `trees` and the like are offsets from its left wall, like its platforms', each
// standing on the road, or [offset, height] raised that far over it (as the map tour sets them)
export function layoutOnRoad(zoneSpecs, zones, { terrain, key }) {
  return zoneSpecs.flatMap((spec, index) =>
    (spec[key] ?? []).map((written) => {
      const [offset, raise = 0] = typeof written === 'number' ? [written] : written;
      const x = zones[index].left + offset;

      return { x, y: groundAt(terrain, x) - raise };
    }),
  );
}

// a zone's `breakables` are [offset, kind], or [offset, kind, 'top'] to stand on the deck over the
// spot, raised that many pixels by a number in place of 'top' or after it; its `fallingPlanks` are the middles of gaps they bridge, flush with the bank beside the gap
function layoutLakeProps(zoneSpecs, zones, terrain) {
  const at = (index, offset) => zones[index].left + offset;
  const bankBeside = (x) => groundAt(terrain, x - FALLING_PLANKS.width / 2 - 1);

  return {
    breakables: zoneSpecs.flatMap((spec, index) =>
      (spec.breakables ?? []).map(([offset, kind, where, lift = 0]) => {
        const x = at(index, offset);
        const floor = where === 'top' ? highestSurfaceAt(terrain, x) : groundAt(terrain, x);

        return { x, y: floor - (typeof where === 'number' ? where : lift), kind };
      }),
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

// a zone's `shallows` are [from, to] offsets where its ground stands in seen water (a moat's
// causeway): the water lies over its foot there, as in its pools
function layoutShallows(zoneSpecs, zones) {
  return zoneSpecs.flatMap((spec, index) =>
    (spec.shallows ?? []).map(([from, to]) => ({
      from: zones[index].left + from,
      to: zones[index].left + to,
    })),
  );
}

// every road hazard a mission's zones place, by the key the zones list them under
export function layoutRoadProps(zoneSpecs, zones, terrain) {
  const onRoad = (key) => layoutOnRoad(zoneSpecs, zones, { terrain, key });

  return {
    kegs: onRoad('kegs'),
    trees: onRoad('trees'),
    campfires: [...onRoad('campfires'), ...layoutOilFires(zoneSpecs, zones, terrain)],
    hammers: onRoad('hammers'),
    conveyors: layoutConveyors(zoneSpecs, zones, terrain),
    spikeTraps: onRoad('spikeTraps'),
    boulders: onRoad('boulders'),
    quicksand: onRoad('quicksand'),
    vents: onRoad('vents'),
    slabs: onRoad('slabs'),
    towers: onRoad('towers'),
    nests: onRoad('nests'),
    fallingBlocks: layoutFallingBlocks(zoneSpecs, zones, terrain),
    rootStrikes: layoutRootStrikes(zoneSpecs, zones),
    timberProps: layoutTimberProps(zoneSpecs, zones, terrain),
    crumbles: layoutCrumbles(zoneSpecs, zones, terrain),
    covers: layoutCovers(zoneSpecs, zones, terrain),
    shallows: layoutShallows(zoneSpecs, zones),
    ...layoutLakeProps(zoneSpecs, zones, terrain),
  };
}
