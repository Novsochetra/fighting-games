import { PAINTED_BACKDROPS } from '../../../../src/data/backdrops/index.js';
import { layoutMission } from '../../../../src/data/missions/layout.js';
import { specOfMap } from '../../../../src/data/missions/map-spec.js';
import { createRoadHazards } from '../../../../src/sim/hazards/road-hazards.js';
import { createCrates } from '../../../../src/sim/items/crates.js';

function layOut(map, index) {
  try {
    return layoutMission(specOfMap(map), index);
  } catch {
    // a map half made in the editor may not lay out yet: it shows the boxes alone until it does
    return null;
  }
}

export function stageOfMap(map, index) {
  const mission = layOut(map, index);
  if (!mission || !PAINTED_BACKDROPS[mission.theme]) {
    return null;
  }

  const world = {
    tickCount: 0,
    terrain: mission.terrain,
    projectiles: [],
    crates: createCrates(mission.crates),
    ...createRoadHazards(mission),
  };

  return { mission, world };
}
