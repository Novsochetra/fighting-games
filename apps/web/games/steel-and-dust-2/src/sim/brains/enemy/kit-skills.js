import { hasMirages } from '../../bosses/mirage.js';
import { heroNear } from '../../coop/heroes.js';
import { startMove } from '../../fighters/actions.js';
import { isLate } from './kit-phase.js';
import { noteMove, skillOwed } from './kit-turns.js';

function standsAlone(game) {
  return !game.fighters.some(
    (fighter) => fighter.side === 'enemy' && !fighter.def.boss && fighter.state !== 'ko',
  );
}

function canUse(game, skill, { boss, state, distance }) {
  const [near, far] = skill.range;

  return (
    game.tickCount >= (state.readyAt[skill.move] ?? 0) &&
    distance >= near &&
    distance <= far &&
    (!skill.alone || standsAlone(game)) &&
    (!skill.noMirages || !hasMirages(boss)) &&
    (!skill.airborne || heroNear(game, boss.x).airborne)
  );
}

// what each skill of his plays now: some change once he has turned
const playsNow = ({ skills }, { swaps }) =>
  skills.map((skill) => ({ ...skill, plays: swaps?.[skill.move] ?? skill.move }));

function useSkill(game, boss, { skill, state, phase }) {
  const { move, plays, cooldown } = skill;
  startMove(game, boss, plays);
  noteMove(game, boss, plays);
  state.readyAt[move] = game.tickCount + Math.round(cooldown * phase.cooldown);
  state.owesSkill = false;

  const repeats = (phase.chains?.[move] ?? 1) - 1;
  state.chain = repeats > 0 ? { move, left: repeats } : null;
}

export function trySkill(game, boss, { kit, state, distance, phase }) {
  for (const skill of playsNow(kit, phase)) {
    const again = kit.opensWith && skill.plays === state.last;
    const can = !again && canUse(game, skill, { boss, state, distance });
    if (can && Math.random() < skill.chance) {
      useSkill(game, boss, { skill, state, phase });
      return true;
    }
  }

  return false;
}

// a boss who opens with some (kit-turns.js) uses a skill for sure when he owes one, however near the hero is
export function payTurn(game, boss, { kit, state, phase }) {
  if (!kit.opensWith || !(state.owesSkill || isLate(boss, kit))) {
    return false;
  }

  const skill = skillOwed(game, boss, { kit, skills: playsNow(kit, phase) });
  useSkill(game, boss, { skill, state, phase });

  return true;
}
