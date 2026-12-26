import { VIEW_WIDTH } from '../../config.js';
import { BALAHA } from '../../data/gallop-run.js';
import { leadHero } from '../coop/heroes.js';
import { approach, comeOver, farRun, rear, waitToBeSeen, waitUntilCalled } from './balaha-comes.js';
import { gallopOn, pull, runAshore } from './balaha-runs.js';
import { kneel, riseUp, runOff, stand } from './balaha-goes.js';
import { leapAshore } from './balaha-leaps.js';

// the horse Balaha, who comes to the gong. He is no fighter, so nothing on the road can strike him;
// `mode` is what he does, `clock` for how long, `gait` how far through his gallop he is
export function createBalaha() {
  return {
    mode: 'away',
    clock: 0,
    x: 0,
    y: BALAHA.waterY,
    facing: -1,
    pose: null,
    hop: 0,
    gait: 0,
    lead: BALAHA.lead.slack,
  };
}

const MODES = {
  away: waitUntilCalled,
  far: farRun,
  near: waitToBeSeen,
  coming: approach,
  rearing: rear,
  waiting: comeOver,
  pulling: pull,
  ashore: leapAshore,
  landed: runAshore,
  standing: stand,
  kneeling: kneel,
  rising: riseUp,
  going: gallopOn,
  farewell: runOff,
};

const UNMET = new Set(['far', 'near', 'coming', 'rearing', 'waiting']);

export function updateBalaha(game, gallop, raft) {
  const { horse } = gallop;
  // he does not come for a hero already past the lake without him (a checkpoint, the tour's seek)
  if (UNMET.has(horse.mode) && leadHero(game).x > gallop.lake.to + VIEW_WIDTH) {
    horse.mode = 'gone';
  }

  const before = horse.mode;
  horse.clock += 1;
  MODES[horse.mode]?.({ game, gallop, horse, raft });
  if (horse.mode !== before) {
    horse.clock = 0;
  }
}
