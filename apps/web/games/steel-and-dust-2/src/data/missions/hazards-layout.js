import { layoutConveyors } from '../conveyors.js';
import { layoutCovers } from './covers-layout.js';
import { layoutCrumbles } from './crumbles-layout.js';
import { layoutDerricks } from './derricks-layout.js';
import { layoutLamps } from './lamps-layout.js';
import { layoutLures, layoutLuresBelow } from './lure-layout.js';
import { layoutFires } from './bat-stream-layout.js';
import { layoutOilFires } from './oil-fires-layout.js';
import { layoutFallingPlanks } from './planks-layout.js';
import {
  layoutFallingBlocks,
  layoutRootStrikes,
  layoutTimberProps,
} from './root-hazards-layout.js';
import { layoutShallows } from './shallows-layout.js';
import { layoutSlabs } from './slabs-layout.js';
import { layoutSwingBlocks } from './swing-blocks-layout.js';
import { groundAt, highestSurfaceAt } from './terrain.js';
import { layoutWallPlaces } from './wall-places.js';
import { layoutTopples } from './topples-layout.js';

// what else a thing of a zone's list is, said last: an object, or a name alone for the usual one of them (`key`)
const extrasOf = (extra, key) => (typeof extra === 'string' ? { [key]: extra } : extra);

// a zone's `kegs`, `trees` and the like are offsets from its left wall, like its platforms', each
// standing on the road, or [offset, height] raised that far over it (as the map tour sets them), and after
// that what else one of them is: a fence with a deck over it for a way past it is `{ ownFloor: true }`, one
// of another look of its mission's `lakeProps` (a gate) `{ look: 'gate' }`, or 'gate' alone
export function layoutOnRoad(zoneSpecs, zones, { terrain, key }) {
  return zoneSpecs.flatMap((spec, index) =>
    (spec[key] ?? []).map((written) => {
      const [offset, raise = 0, extra] = [written].flat();
      const x = zones[index].left + offset;

      return { x, y: groundAt(terrain, x) - raise, ...extrasOf(extra, 'look') };
    }),
  );
}

// a zone's `breakables` are [offset, kind], or [offset, kind, 'top'] to stand on the deck over the
// spot, raised that many pixels by a number in place of 'top' or after it, and after that what else it is:
// the sheet it is drawn from where it is not its road's, or { look, aboard }, the frame it is drawn as, and
// that it lies on a boat and goes along with it; planks-layout.js lays its `fallingPlanks`
function layoutLakeProps(zoneSpecs, zones, terrain) {
  const at = (index, offset) => zones[index].left + offset;

  return {
    breakables: zoneSpecs.flatMap((spec, index) =>
      (spec.breakables ?? []).map(([offset, kind, where, lift = 0, extra]) => {
        const x = at(index, offset);
        const floor = where === 'top' ? highestSurfaceAt(terrain, x) : groundAt(terrain, x);
        const y = floor - (typeof where === 'number' ? where : lift);

        return { x, y, kind, ...extrasOf(extra, 'sheet') };
      }),
    ),
    fences: layoutOnRoad(zoneSpecs, zones, { terrain, key: 'fences' }),
    fallingPlanks: layoutFallingPlanks(zoneSpecs, zones, terrain),
  };
}

// every road hazard a mission's zones place, by the key the zones list them under
export function layoutRoadProps(zoneSpecs, zones, terrain) {
  const onRoad = (key) => layoutOnRoad(zoneSpecs, zones, { terrain, key });

  return {
    kegs: onRoad('kegs'),
    trees: onRoad('trees'),
    campfires: [...onRoad('campfires'), ...layoutOilFires(zoneSpecs, zones, terrain)],
    fires: layoutFires(zoneSpecs, zones, terrain),
    hammers: onRoad('hammers'),
    conveyors: layoutConveyors(zoneSpecs, zones, terrain),
    spikeTraps: onRoad('spikeTraps'),
    boulders: onRoad('boulders'),
    quicksand: onRoad('quicksand'),
    vents: onRoad('vents'),
    slabs: layoutSlabs(zoneSpecs, zones, terrain),
    towers: onRoad('towers'),
    nests: onRoad('nests'),
    fallingBlocks: layoutFallingBlocks(zoneSpecs, zones, terrain),
    rootStrikes: layoutRootStrikes(zoneSpecs, zones),
    timberProps: layoutTimberProps(zoneSpecs, zones, terrain),
    crumbles: layoutCrumbles(zoneSpecs, zones, terrain),
    topples: layoutTopples(zoneSpecs, zones, terrain),
    covers: layoutCovers(zoneSpecs, zones, terrain),
    shallows: layoutShallows(zoneSpecs, zones, terrain),
    derricks: layoutDerricks(zoneSpecs, zones),
    lures: layoutLures(zoneSpecs, zones),
    luresBelow: layoutLuresBelow(zoneSpecs, zones),
    lamps: layoutLamps(zoneSpecs, zones),
    wallPlaces: layoutWallPlaces(zoneSpecs, zones),
    swingBlocks: layoutSwingBlocks(zoneSpecs, zones, terrain),
    ...layoutLakeProps(zoneSpecs, zones, terrain),
  };
}
