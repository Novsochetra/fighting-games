import { COLORS } from '../../art/colors.js';
import { LIMB } from '../../data/gallop-fight.js';
import { STONE_HIT } from '../../data/towers.js';
import { applyHit } from '../combat/apply-hit.js';
import { addFloatText } from '../fx/effects.js';
import { hazardAttacker } from '../hazards/hazard-attacker.js';

const HEADROOM = 14;
// it throws a hero as a tower's stone does, for less
const HERO_HIT = { ...STONE_HIT.hero, damage: LIMB.damage };

const stands = (deck, { y }) => Math.abs(y - deck.y) < HEADROOM;
const under = ({ x, width }, fighter) => fighter.x > x && fighter.x < x + width;
const within = ([from, to], limb, { x }) => x > limb.x + from && x < limb.x + to;

// up on the thatch the limb itself, on the open deck the twigs that hang from it
export function inItsWay(raft, limb, fighter) {
  const [roof] = raft.roofs;
  if (stands(roof, fighter)) {
    return under(roof, fighter) && within(LIMB.roof, limb, fighter);
  }

  return (
    stands(raft, fighter) &&
    under(raft, fighter) &&
    fighter.x > raft.x + LIMB.stern &&
    !under(roof, fighter) &&
    within(LIMB.deck, limb, fighter)
  );
}

function sweep(game, limb, target) {
  const hero = target.side === 'player';
  const from = { x: target.x + 8, direction: -1, side: hero ? 'enemy' : 'player' };
  const attacker = hazardAttacker(from, hero ? 'none' : 'axe');
  const move = hero ? HERO_HIT : STONE_HIT.raider;

  limb.struck.add(target);
  applyHit(game, { attacker, target, move, x: target.x, y: target.y - 16 });
  game.io.sfx('break', false, { x: target.x });
}

function warn(game, limb, raft) {
  const [roof] = raft.roofs;
  if (limb.warned || limb.x - (roof.x + roof.width) > LIMB.warns) {
    limb.since += limb.warned ? 1 : 0;

    return;
  }

  limb.warned = true;
  addFloatText(game, {
    x: roof.x + roof.width / 2,
    y: roof.y - 34,
    text: 'Get under!',
    color: COLORS.gold,
  });
}

const canBeStruck = ({ struck }, fighter) =>
  !struck.has(fighter) && fighter.state !== 'ko' && !fighter.rides;

// it stands in the lake, so it comes on as the lake does
function comeOn(game, gallop, { raft, passed }) {
  const { limb } = gallop;
  limb.x -= passed;
  warn(game, limb, raft);
  game.fighters
    .filter((one) => canBeStruck(limb, one) && inItsWay(raft, limb, one))
    .forEach((target) => sweep(game, limb, target));

  if (limb.x < raft.x + LIMB.gone) {
    gallop.limb = null;
  }
}

const isFought = (game, gallop) =>
  game.stage.zoneIndex === gallop.index &&
  game.stage.waveIndex === LIMB.wave &&
  game.fighters.some(({ side, state }) => side === 'enemy' && state !== 'ko');

export function bringLimb(game, gallop, raft) {
  gallop.limbCame = true;
  gallop.limb = { x: raft.x + LIMB.from, struck: new Set(), warned: false, since: 0 };
  game.io.sfx('crumble', false, { x: raft.x + raft.width });
}

export function updateLimb(game, gallop, { raft, passed }) {
  if (gallop.limb) {
    comeOn(game, gallop, { raft, passed });
  }

  if (gallop.limbCame) {
    return;
  }

  if (!isFought(game, gallop)) {
    gallop.limbIn = LIMB.first;

    return;
  }

  gallop.limbIn -= 1;
  if (gallop.limbIn <= 0) {
    bringLimb(game, gallop, raft);
  }
}
