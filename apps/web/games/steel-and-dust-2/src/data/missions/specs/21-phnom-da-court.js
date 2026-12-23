import { COURT_DRESS } from './21-phnom-da-court-dress.js';
import { gridOf } from './21-phnom-da-grid.js';

const { at, floors } = gridOf(12);

const LANDING = 16;
const STEP = 48;
const PIER = 64;
const PAVING = 32;
const PLINTH = 48;
const LOOT = 72;
const LOOKOUT = 88;

export const TOWERS_COURT = {
  boss: 'yeak',
  // on the bare paving, where his twin stands clear at his shoulder
  bossWaitsAt: 172,
  // clear of the shear legs with his club behind him, and across the open water to the tower's stair
  bossBounds: [158, 220],
  // the first raider he calls comes in over the water, onto the lookout
  lookout: { kind: 'knife', at: 84, rise: LOOKOUT },
  // the empty one of the layer `court-guards`: its middle, and the screen's rows of its cap and foot
  pedestal: { at: 194, row: 104, foot: 142 },
  label: "The Tower's Court",
  scene: 'court',
  tiles: 'pd-court',
  ambience: { water: 0.3, wind: 0.3, insects: 0.15, echo: 0.1, calls: { bell: 22 } },
  // the gold water at the causeway's back, where he wades from the start
  flood: { levels: [-8, -16], turned: 35, behind: 41 },
  // the raiders' landing in the open water under their stage, a step up to the causeway's pier over
  // the flood, the bare paving he is fought on, the two treads up to the tower's plinth
  ground: floors({ from: PAVING, to: 384 }, [
    [3, LANDING],
    [5, STEP],
    [6, PIER],
    [8, PAVING],
    [16, 40],
    [17, PLINTH],
  ]),
  moats: [[-300, at(3), 'air']],
  platforms: [
    { at: at(-1), width: 64, top: PAVING, kind: 'tile', bare: true, solid: true },
    // the lookout lashed across the shear legs, clear of the stage that comes up beside it, its far
    // end over the pier
    { at: at(3), width: 48, top: LOOKOUT, kind: 'tile', bare: true },
    // the raiders' loot under its oilcloth, painted with the tower whose plinth it stands on
    { at: 342, width: 32, top: LOOT, kind: 'tile', bare: true },
  ],
  hollows: [
    // the landing is a picture of its own, planks on two posts
    [at(3), at(5), LANDING],
  ],
  dress: COURT_DRESS,
};
