import { LIMB, PERCHED } from '../../data/gallop-fight.js';
import { spawnOntoDeck } from './boarders.js';
import { bringLimb } from './limb.js';

// two of the last wave come neither by raft nor out of the water: they sit on the drowned tree's limb
// and let themselves down onto the raft as it goes by over it
export function seatInTree({ gallop, stage }, kind) {
  const { kinds } = PERCHED;
  if (stage.waveIndex !== LIMB.wave || !kinds.includes(kind)) {
    return false;
  }

  const [along, up] = PERCHED.seats[gallop.perched.length];
  gallop.perched.push({ kind, along, up, drop: PERCHED.drops[gallop.perched.length] });

  return true;
}

function letDown(game, gallop, { kind, up, x }) {
  const raider = spawnOntoDeck(game, kind, { x, y: LIMB.y - up, vy: PERCHED.hop });
  // it does not strike the ones it brought
  gallop.limb.struck.add(raider);
  game.io.sfx('jump', false, { x });
}

// how far the tree still has to come before he lets himself down
export const waysOff = ({ limb }, { roofs: [roof] }, { along, drop }) =>
  limb.x + along - roof.x - drop;

export function updatePerched(game, gallop, raft) {
  if (!gallop.perched.length) {
    return;
  }

  if (!gallop.limb) {
    bringLimb(game, gallop, raft);
  }

  const due = (sitting) => waysOff(gallop, raft, sitting) <= 0;
  for (const sitting of gallop.perched.filter(due)) {
    letDown(game, gallop, { ...sitting, x: gallop.limb.x + sitting.along });
  }

  gallop.perched = gallop.perched.filter((sitting) => !due(sitting));
}
