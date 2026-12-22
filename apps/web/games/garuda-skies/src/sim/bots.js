import { BOT_LEVELS, GUN } from '../data/rules.js';
import { clamp, turnBetween } from '../lib/scalar.js';
import { lengthOf } from '../lib/vectors.js';
import { offsetBetween } from '../lib/wrapped.js';
import { leadOffset } from './aim.js';
import { seatOf } from './combat.js';
import { spotOf } from './jet.js';
import { launch, missilesAt, shakeOff } from './launching.js';
import { isLocked } from './seat.js';
import { startRoll } from './fly.js';

const TOO_CLOSE = 190;

export const createBrain = (level, random) => ({
  ...BOT_LEVELS[level],
  target: null,
  choose: 0,
  fire: 5 + random() * 5,
  break: 0,
  breakSide: 1,
  sway: random() * 9,
  warned: null,
});

// A person hunted by every bot at once would never get to fly, so only so many may.
function isCrowded({ seats }, seat, other) {
  const hunters = seats.filter(({ brain }) => brain?.target === other.id && brain !== seat.brain);

  return !other.brain && hunters.length >= seat.brain.crowd;
}

function chooseTarget(match, seat) {
  const { random, seats } = match;
  const near = seats
    .filter((other) => other !== seat && other.alive && !isCrowded(match, seat, other))
    .map((other) => ({
      id: other.id,
      gap: lengthOf(offsetBetween(spotOf(seat.jet), spotOf(other.jet))) * (0.7 + random() * 0.6),
    }))
    .sort((first, second) => first.gap - second.gap);

  return near[0]?.id ?? null;
}

const wander = ({ jet, brain }, time) => ({
  turn: Math.sin(time * 0.3 + brain.sway) * 0.5,
  pitch: clamp((520 - jet.y) * 0.002, -0.3, 0.3),
  burner: false,
});

function dodge(match, seat, missile) {
  const { brain, jet } = seat;
  const { random } = match;

  if (brain.warned !== missile.id && missile.gap < 380) {
    brain.warned = missile.id;
    if (random() < brain.dodge && startRoll(jet, brain.breakSide)) {
      shakeOff(match, seat);
      match.emit('roll', { seat });
    }
  }

  return { turn: brain.breakSide * brain.effort, pitch: jet.y < 500 ? 0.5 : -0.4, burner: true };
}

function chase(match, seat, target) {
  const { brain, jet } = seat;
  const offset = leadOffset(jet, target.jet, GUN.speed);
  const distance = lengthOf(offset);
  if (distance < TOO_CLOSE) {
    brain.break = 1.4;
    brain.breakSide = match.random() < 0.5 ? -1 : 1;
  }

  const wobble = Math.sin(match.time * 1.3 + brain.sway) * brain.wobble;
  const gap = turnBetween(jet.heading, Math.atan2(offset[0], offset[2]) + wobble);
  const climb = Math.atan2(offset[1], Math.hypot(offset[0], offset[2])) + wobble;
  const isBehind = Math.abs(gap) > 1.6;

  return {
    turn: clamp(gap * 2.3, -1, 1) * brain.effort,
    pitch: clamp(climb, -0.75, 0.75),
    burner: distance > 1300 && !isBehind && seat.boost > 0.3,
  };
}

function shoot(match, seat, seconds) {
  const { brain } = seat;
  brain.fire -= seconds;

  if (brain.fire <= 0 && isLocked(seat) && launch(match, seat)) {
    brain.fire = brain.patience * (0.7 + match.random() * 0.8);
  }
}

export function thinkBot(match, seat, seconds) {
  const { brain } = seat;
  const [missile] = missilesAt(match, seat).sort((first, second) => first.gap - second.gap);
  if (missile && missile.gap < 900) {
    return dodge(match, seat, missile);
  }

  if (brain.break > 0) {
    brain.break -= seconds;
    return { turn: brain.breakSide * 0.9 * brain.effort, pitch: 0.25, burner: true };
  }

  brain.choose -= seconds;
  if (brain.choose <= 0) {
    brain.choose = 2.5 + match.random() * 3;
    brain.target = chooseTarget(match, seat);
  }

  const target = seatOf(match, brain.target);
  if (!target?.alive) {
    brain.choose = 0;
    return wander(seat, match.time);
  }

  shoot(match, seat, seconds);

  return chase(match, seat, target);
}
