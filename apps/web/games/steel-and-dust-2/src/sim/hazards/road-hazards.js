import { createBoats, updateBoats } from './boats.js';
import { createBreakables, updateBreakables } from './breakables.js';
import { createCampfires, updateCampfires } from './campfires.js';
import { createCovers, updateCovers } from './covers.js';
import { createConveyors, updateConveyors } from './conveyors.js';
import { createDerricks, updateDerricks } from './derrick-swing.js';
import { createFallingBlocks, updateFallingBlocks } from './falling-blocks.js';
import { createFallingPlanks, updateFallingPlanks } from './falling-planks.js';
import { createRootStrikes, updateRootStrikes } from './root-strikes.js';
import { createTimberProps, updateTimberProps } from './timber-props.js';
import { createStreamHazards, updateStreamHazards } from './stream-hazards.js';
import { createCrumbles, updateCrumbles } from './crumbles.js';
import { updateStorm } from '../bosses/storm-front.js';
import { updateWind } from '../stage/wind.js';
import { createLamps, updateLamps } from '../stage/lamps.js';
import { createLures, updateLures } from '../stage/lure.js';
import { createLuresBelow, updateLuresBelow } from '../stage/lure-below.js';
import { createGallop, updateGallop } from '../gallop/index.js';
import { updateWingShadow } from '../stage/wing-shadow.js';
import { createFences, updateFences } from './fences.js';
import { updateFloodDrift } from './flood-drift.js';
import { updateFishLeap } from './fish-leaps.js';
import { createHammers, updateHammers } from './hammers.js';
import { createKegs, updateKegs } from './kegs.js';
import { createLakeRaid, updateLakeRaid } from './lake-raid.js';
import { createNests, updateNests } from './nests.js';
import { createQuicksand, updateQuicksand } from './quicksand.js';
import { createSlabs, updateSlabs } from './slabs.js';
import { createSpikeTraps, updateSpikeTraps } from './spike-traps.js';
import { updateStepBlocks } from './step-blocks.js';
import { updateEclipseRoad } from './eclipse-road.js';
import { createSwingBlocks } from './swing-blocks.js';
import { createTempleBoulders, updateTempleBoulders } from './temple-boulders.js';
import { createTopples, updateTopples } from './topples.js';
import { updateThornPricks } from './thorn-pricks.js';
import { createTowers, updateTowers } from './towers.js';
import { createTrees, updateTrees } from './trees.js';
import { createVents, updateVents } from './vents.js';
import { createWading, updateWading } from './wading.js';
import { createWallPlaces } from '../wall/places.js';

// a fresh set of the mission's road hazards for a run, from where its layout put them
export function createRoadHazards(mission) {
  return {
    kegs: createKegs(mission.kegs),
    trees: createTrees(mission.trees),
    campfires: createCampfires(mission.campfires),
    hammers: createHammers(mission.hammers),
    conveyors: createConveyors(mission.conveyors),
    spikeTraps: createSpikeTraps(mission.spikeTraps),
    boulders: createTempleBoulders(mission.boulders),
    quicksand: createQuicksand(mission.quicksand),
    vents: createVents(mission.vents),
    slabs: createSlabs(mission.slabs),
    towers: createTowers(mission.towers),
    nests: createNests(mission.nests),
    boats: createBoats(mission.boats),
    gallop: createGallop(mission),
    fishLeap: null,
    breakables: createBreakables(mission.breakables),
    fences: createFences(mission.fences),
    fallingPlanks: createFallingPlanks(mission.fallingPlanks),
    fallingBlocks: createFallingBlocks(mission.fallingBlocks),
    rootStrikes: createRootStrikes(mission.rootStrikes),
    timberProps: createTimberProps(mission.timberProps),
    crumbles: createCrumbles(mission.crumbles),
    topples: createTopples(mission.topples),
    covers: createCovers(mission.covers, mission.zones),
    wallPlaces: createWallPlaces(mission.wallPlaces),
    wallPeace: 0,
    lakeRaid: createLakeRaid(),
    stepBlocks: [],
    swingBlocks: createSwingBlocks(mission.swingBlocks),
    floodDrift: null,
    derricks: createDerricks(mission.derricks),
    wading: createWading(mission.shallows),
    lures: createLures(mission.lures),
    luresBelow: createLuresBelow(mission.luresBelow),
    lamps: createLamps(mission.lamps),
    ...createStreamHazards(mission),
  };
}

// everything on the road that acts on the fight, each tick
export function updateRoadHazards(game) {
  updateKegs(game);
  updateTrees(game);
  updateCampfires(game);
  updateHammers(game);
  updateConveyors(game);
  updateSpikeTraps(game);
  updateTempleBoulders(game);
  updateQuicksand(game);
  updateVents(game);
  updateSlabs(game);
  updateTowers(game);
  updateNests(game);
  updateGallop(game);
  updateBoats(game);
  updateFishLeap(game);
  updateBreakables(game);
  updateThornPricks(game);
  updateFences(game);
  updateFallingPlanks(game);
  updateTimberProps(game);
  updateFallingBlocks(game);
  updateRootStrikes(game);
  updateWind(game);
  updateStorm(game);
  updateWingShadow(game);
  updateStreamHazards(game);
  updateCrumbles(game);
  updateTopples(game);
  updateCovers(game);
  updateLakeRaid(game);
  updateStepBlocks(game);
  updateFloodDrift(game);
  updateDerricks(game);
  updateWading(game);
  updateLures(game);
  updateLuresBelow(game);
  updateLamps(game);
  updateEclipseRoad(game);
}
