import { missionOf } from '../../sim/stage/mission.js';

// reaches past anything on the road, so a cut at a jamb holds all of the hero on its side of it
const FAR = 2000;
// the sill's step is climbed over the last of the run up to the hole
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

export function stepRise(doorway, x) {
  const climbed = (x - doorway.left + STEP_RUN) / STEP_RUN;

  return doorway.rise * Math.min(1, Math.max(0, climbed));
}

export function clipAtFarJamb(context, doorway, { heroSide }) {
  const jamb = doorway.right;

  context.beginPath();
  context.rect(heroSide ? jamb - FAR : jamb, -FAR, FAR, FAR * 2);
  context.clip();
}
