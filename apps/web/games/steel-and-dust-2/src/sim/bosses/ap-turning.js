import { preyOf, sideOf } from './ap-prey.js';

// how far her hair has come from its hang to how it streams behind her as she glides, a step for each
// frame drawn between the two (`setOff` of her sheet)
export const HANGS = 0;
// for so many ticks each the two frames of her `turn` strip show, once she has turned round
const TURN_TICKS = 3;
const TURN_FRAMES = 2;
const LONG_AGO = -Infinity;

export const hairOf = (boss) =>
  (boss.ai.hair ??= {
    ...{ level: HANGS, since: 0, rests: 0, turnedAt: LONG_AGO },
    ...{ turns: false, arrives: false },
  });

const sinceTurned = (boss) => boss.animTime - hairOf(boss).turnedAt;

export const isMidTurn = (boss) => sinceTurned(boss) < TURN_TICKS * TURN_FRAMES;

export const isTurning = (boss) => hairOf(boss).turns;

// her head turns round only while her hair hangs: with a hero behind her she first lets it fall
export function turnTo(boss, prey) {
  const hair = hairOf(boss);
  const facing = -sideOf(boss, prey);
  const isBehind = facing !== boss.facing;
  hair.turns = isBehind && (hair.level !== HANGS || isMidTurn(boss));
  if (isBehind && !hair.turns) {
    boss.facing = facing;
    hair.turnedAt = boss.animTime;
  }
}

export function facePrey(game, boss) {
  const prey = preyOf(game, boss);
  turnTo(boss, prey);

  return prey;
}

// out of sight she needs no time for it, and nobody sees her head go round
export function appearFacing(game, boss) {
  boss.facing = -sideOf(boss, preyOf(game, boss));
  hairOf(boss).turnedAt = LONG_AGO;
}

// she turns as she drifts and as she makes ready; what stops her or strikes has frames of its own
const showsTurn = ({ state, move, moveTime, yielding }) =>
  !yielding &&
  (state === 'idle' ||
    state === 'walk' ||
    (state === 'attack' && !move.exposed && moveTime <= move.startup));

export function turningFrame(boss) {
  if (!isMidTurn(boss) || !showsTurn(boss)) {
    return null;
  }

  return ['turn', Math.max(0, Math.floor(sinceTurned(boss) / TURN_TICKS))];
}
