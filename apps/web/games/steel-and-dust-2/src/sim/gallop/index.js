import { isConvoy, sail } from '../hazards/boat-motion.js';
import { fallAstern } from './astern.js';
import { createBalaha, updateBalaha } from './balaha.js';
import { updateBoarders } from './boarders.js';
import { bobOf } from './bob.js';
import { updateClimbers } from './climbers.js';
import { dock } from './docking.js';
import { settleGear } from './gear.js';
import { holdBack } from './harness.js';
import { updateIsle } from './isle.js';
import { spreadRaiders } from './lane.js';
import { updateLeaps } from './leaps.js';
import { updateLimb } from './limb.js';
import { driftLoose, freeAnimals } from './loose-animals.js';
import { updatePerched } from './perched.js';
import { updatePlunges } from './plunges.js';
import { updatePrints } from './prints.js';
import { createRun, updateRun } from './run.js';
import { updateStranded } from './stranded.js';
import { landOffThatch } from './thatch.js';
import { holdTitle } from './title.js';
import { tumbleIn } from './tumbles.js';
import { updateWaits } from './waits.js';
import { weighDown } from './weight.js';
import { placeWords } from './words.js';

export function createGallop(mission) {
  const index = mission.zones.findIndex((zone) => zone.gallop);
  if (index < 0) {
    return null;
  }

  const { left, right, gallop } = mission.zones[index];
  const lake = mission.terrain.water.find(
    (span) => span.lake && span.from >= left && span.to <= right,
  );

  return {
    index,
    lake,
    beats: gallop,
    run: createRun(gallop),
    horse: createBalaha(),
    prints: [],
    plunges: [],
    struck: Infinity,
    loose: [],
    leaps: [],
    leapt: 0,
    climbers: [],
    wet: [],
    limb: null,
    limbIn: 0,
    limbCame: false,
    perched: [],
    dips: [],
    aloft: new Set(),
    offThatch: new Set(),
    rustle: Infinity,
    title: null,
    isle: 0,
    cover: null,
    stranded: [],
    tosses: [],
  };
}

export const raftOf = (game) => game.boats.find(isConvoy);

// the water runs on past the raft while it holds its place: its pictures go along by as much
function slideWater(game, { index, run }) {
  const flood = (game.terrain.floods ?? []).find(({ zone }) => zone === index);
  if (flood) {
    flood.slide = -Math.round(run.rush);
  }
}

// a raft racing in makes for a deck that sails on, so it is taken along by as much
function keepUp(game, { run }) {
  for (const boat of game.boats) {
    if (boat.state === 'racing') {
      sail(game, boat, run.step);
      holdBack(game, boat);
    }
  }
}

function fightAboard(game, gallop, { raft, passed }) {
  updateClimbers(game, gallop, raft);
  updateLimb(game, gallop, { raft, passed });
  updatePerched(game, gallop, raft);
  updateBoarders(game, raft);
  spreadRaiders(game, raft);
  updateWaits(game, raft);
  tumbleIn(game, raft);
  freeAnimals(game, gallop);
  driftLoose(game, gallop, passed);
}

export function updateGallop(game) {
  const { gallop } = game;
  const raft = gallop && raftOf(game);
  if (!raft) {
    return;
  }

  raft.run = gallop.run;
  const before = gallop.run.rush;
  updateRun(game, gallop, raft);

  keepUp(game, gallop);
  slideWater(game, gallop);
  updateBalaha(game, gallop, raft);
  holdTitle(game, gallop);
  updateIsle(game, gallop);

  const passed = gallop.run.rush - before;
  updatePrints(gallop, passed);
  updatePlunges(game, gallop, passed);
  updateStranded(game, gallop, raft);
  updateLeaps(gallop, game.boats);
  fightAboard(game, gallop, { raft, passed });
  settleGear(game, raft);
  fallAstern(game, raft, passed);

  landOffThatch(game, gallop, raft);
  weighDown(game, gallop, raft);
  if (game.stage.zoneIndex === gallop.index) {
    placeWords(game);
  }

  dock(game, gallop, raft);

  const bob = bobOf(game, gallop);
  game.boats.forEach((boat) => {
    boat.bob = bob;
  });
}
