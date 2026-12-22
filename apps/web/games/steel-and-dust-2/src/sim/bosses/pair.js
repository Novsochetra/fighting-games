import { createFighter } from '../fighters/create-fighter.js';
import { startMove } from '../fighters/actions.js';
import { releaseToken } from '../fighters/tokens.js';
import { addDust } from '../fx/particles.js';
import { refreshPose } from '../pose/refresh-pose.js';
import { nearestPlinth, pairGroundAt, plinthSpot, sittingFace } from './pair-ground.js';
import { isAsleep } from './pair-state.js';

const SHARED = ['hp', 'maxHp'];

// one health for two bodies: the twin's is the leader's own, so whatever wounds one wounds both and
// everything that reads a boss's health reads the pair's
function pairUp(lead, twin) {
  for (const key of SHARED) {
    Object.defineProperty(twin, key, {
      get: () => lead[key],

      set: (value) => {
        lead[key] = value;
      },

      enumerable: true,
      configurable: true,
    });
  }

  Object.assign(lead, { twin });
  Object.assign(twin, { twin: lead, lead });
}

function sit(game, lion, { ground, home }) {
  const spot = plinthSpot(game, ground, home);

  Object.assign(lion, { ...spot, vx: 0, vy: 0, entering: false, airborne: false });
  Object.assign(lion.ai, { ground, home, held: spot });
  lion.facing = sittingFace(ground, home);
  startMove(game, lion, 'lionAsleep');
  refreshPose(lion);
}

export function giveTwin(game, lead) {
  if (!lead.def.twin || lead.twin) {
    return;
  }

  const ground = pairGroundAt(game, lead.x);
  const [near, far] = ground.plinths;
  const leadsLeft = Math.abs(lead.x - near) <= Math.abs(lead.x - far);
  const twin = createFighter('enemy', lead.def.twin, lead.x, lead.y);

  Object.assign(lead.ai, { ground, home: leadsLeft ? near : far });
  pairUp(lead, twin);
  game.fighters.push(twin);
  sit(game, twin, { ground, home: leadsLeft ? far : near });
}

export function layToSleep(game, lead) {
  if (!lead.def.twin) {
    return;
  }

  giveTwin(game, lead);
  sit(game, lead, lead.ai);
}

// the leader wakes as he is met; his twin is stone until its own turn comes
export function wakeLead(game, lead) {
  if (lead.def.twin && isAsleep(lead)) {
    startMove(game, lead, 'lionWake');
  }
}

// a lion set down with no ground laid out for it (by a test or the tour) goes home to the plinth
// nearest to where it was beaten
function findHome(game, lion) {
  const ground = lion.ai.ground ?? pairGroundAt(game, lion.x);
  const home = lion.ai.home ?? nearestPlinth(ground, lion.x);

  Object.assign(lion.ai, { ground, home });
}

function comeToRest(game, lion) {
  findHome(game, lion);
  Object.assign(lion, { state: 'ko', stateTime: 0, move: null, hitboxActive: false });
  Object.assign(lion, { vx: 0, vy: 0, koBounced: true, frozen: false });
  lion.resting = { step: 'shake', time: 0 };
  lion.trail.length = 0;
  releaseToken(game, lion);
  addDust(game, { x: lion.x, y: lion.y, count: 10 });
}

// beaten, neither is thrown nor broken: both stop where they are, and walk home (pair-home.js)
export function restPair(game, lead) {
  for (const lion of [lead, lead.twin].filter(Boolean)) {
    comeToRest(game, lion);
  }
}
