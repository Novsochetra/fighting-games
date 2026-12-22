import { GUN } from '../data/rules.js';
import { clamp, turnBetween } from '../lib/scalar.js';
import { lengthOf } from '../lib/vectors.js';
import { leadOffset } from './aim.js';

const CONE = 0.3;
const REACH = 1500;
const PULL = 0.42;

export function assistAim(command, { jet }, target, push) {
  if (!target?.alive || push > 0.75) {
    return command;
  }

  const lead = leadOffset(jet, target.jet, GUN.speed);
  const aside = turnBetween(jet.heading, Math.atan2(lead[0], lead[2]));
  const climb = Math.atan2(lead[1], Math.hypot(lead[0], lead[2]));
  const above = climb - jet.pitch;
  if (lengthOf(lead) > REACH || Math.hypot(aside, above) > CONE) {
    return command;
  }

  const share = PULL * (1 - push / 0.75);

  return {
    ...command,
    turn: clamp(command.turn + aside * 3.4 * share, -1, 1),
    pitch: command.pitch * (1 - share) + climb * share,
  };
}
