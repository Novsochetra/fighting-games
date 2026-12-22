import { missionOf } from '../../sim/stage/mission.js';

// reaches past anything on the road, so a cut at a jamb holds all of the hero on its side of it
const FAR = 2000;
// the sill's step is climbed over a stride of the run, the last one up to the hole, or the first
// after a spear's lunge that carried the hero that close or into the hole itself, so it never pops
// up a step at once
const STEP_RUN = 8;
const GOING_IN = new Set(['through', 'enter']);

// a door seen from the side, whose hole the hero is on its way into; the hero is drawn whole up to
// the hole's far jamb, as a front-on door's clip would cut a side-on hole's hero to a scrap
export function sideDoorway(game, fighter) {
  const run = game.gateRun;

  if (fighter !== game.player || run?.way !== 'out' || !GOING_IN.has(run.phase)) {
    return null;
  }

  const { doorway } = missionOf(game).wayOut;

  return doorway.side ? doorway : null;
}

export function stepRise(doorway, { x, runUpFrom }) {
  const start = Math.max(runUpFrom, doorway.left - STEP_RUN);
  const climbed = (x - start) / (Math.max(doorway.left, start + STEP_RUN) - start);

  return doorway.rise * Math.min(1, Math.max(0, climbed));
}

export function clipAtFarJamb(context, doorway, { heroSide }) {
  const jamb = doorway.right;

  context.beginPath();
  context.rect(heroSide ? jamb - FAR : jamb, -FAR, FAR, FAR * 2);
  context.clip();
}
