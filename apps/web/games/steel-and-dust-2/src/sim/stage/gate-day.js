import { BC_GATE } from '../../data/bc-gate.js';
import { missionOf } from './mission.js';

// a road without the gate has no sun to give back
export function cueGateDay(game) {
  const since = game.stage?.sunBackAt;
  if (since === undefined) {
    return;
  }

  const after = game.tickCount - since - BC_GATE.opensAfter;
  const cue = BC_GATE.cues.find((each) => each.after === after);
  const wall = cue && missionOf(game).props.find((prop) => prop.kind === BC_GATE.door);
  if (wall) {
    game.io.sfx(cue.key, false, { vol: cue.vol, rate: cue.rate, x: wall.x });
  }
}
