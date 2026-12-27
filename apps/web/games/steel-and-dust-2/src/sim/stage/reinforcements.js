import { callsNobody, kindsToCall } from '../bosses/helpers.js';
import { leapOntoLookout } from './lookout.js';
import { missionOf } from './mission.js';

const REINFORCEMENT_EVERY = 420;

// the boss calls one of the mission's raiders every few seconds while fewer than two are left; one
// who `fightsAlone` calls nobody
export function callReinforcements(game) {
  const boss = game.boss;
  if (!boss || boss.state === 'ko' || boss.entering || callsNobody(boss)) {
    return;
  }

  if (++game.stage.reinforcementTimer <= REINFORCEMENT_EVERY) {
    return;
  }

  game.stage.reinforcementTimer = 0;
  const helpers = game.fighters.filter(
    (fighter) => fighter.side === 'enemy' && !fighter.def.boss && fighter.state !== 'ko',
  );
  if (helpers.length < 2 && !leapOntoLookout(game)) {
    const { reinforcements, reinforcedFrom } = missionOf(game);
    const kinds = kindsToCall(game, reinforcements);
    const kind = kinds[(Math.random() * kinds.length) | 0];
    const side = Math.random() < 0.5 || reinforcedFrom === 'left' ? -1 : 1;
    game.stage.spawnQueue.push({ kind, side, delay: 1 });
  }
}
