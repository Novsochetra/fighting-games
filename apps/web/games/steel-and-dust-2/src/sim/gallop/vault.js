import { BOAT_KINDS } from '../../data/boats.js';
import { VAULT } from '../../data/gallop-boarding.js';
import { GRAVITY } from '../fighters/physics.js';
import { addPrint } from './prints.js';

const poseOf = ({ vy }) => {
  const past = VAULT.turns.filter((turn) => vy >= turn).length;

  return ['vault', VAULT.frames[past]];
};

function leapOver(game, raft, raider) {
  const aloft = (-2 * VAULT.rise) / GRAVITY;
  const vx = (raft.x + VAULT.lands - raider.x) / aloft;
  Object.assign(raider, {
    ...{ aboard: null, rides: false, sways: 0, airborne: true, state: 'air' },
    ...{ vy: VAULT.rise, vx, facing: 1 },
    boards: { leapt: true, vaults: true },
  });
  raider.posed = poseOf(raider);
  // the pole is set on the lake's floor, off the bow of his raft
  addPrint(game.gallop, { kind: 'spray', x: raider.x + 8, y: raft.y + 12, facing: 1 });
  game.io.sfx('jump', false, { x: raider.x });
}

// the nearest of the crew who has a pole, once their raft is close in
export function sendVaulter(game, raft, boat) {
  const { vaults, bowOver } = BOAT_KINDS[boat.kind];
  const gap = raft.x + bowOver - boat.x - boat.width;
  if (!vaults || boat.vaulted || boat.side > 0 || gap > VAULT.gap) {
    return;
  }

  boat.vaulted = true;
  const vaulter = boat.raiders
    .filter(({ kind, rides }) => rides && kind === VAULT.kind)
    .sort((first, second) => second.x - first.x)[0];
  if (vaulter) {
    leapOver(game, raft, vaulter);
  }
}

export function flyOver(raider) {
  if (raider.boards.vaults) {
    raider.posed = poseOf(raider);
  }
}
