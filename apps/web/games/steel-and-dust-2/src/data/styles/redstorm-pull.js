import { defineMove, normalizeMoves } from '../moves/define-move.js';

// the hook flies out on its chain from the frame where he lets go of it
const THROW = {
  sprite: ['hook_pull', 7],
  drawnFrom: 3,
  settle: 8,
  knockback: [0, 0],
  knockdown: false,
  forward: 0,
};

// the second half of a pull: the chain comes in through its startup (sim/fighters/reel.js) and no
// blow waits at the end, so the raiders stand dazed at his feet and the player picks what comes
// next. It answers to the same input as the throw, so it goes by the same id
function hold(id, next) {
  const moves = normalizeMoves({
    [id]: defineMove({
      name: 'Hook Pull',
      frames: [10, 1, 14],
      damage: 0,
      hitstun: 0,
      next,
      reelsIn: true,
      sprite: ['hook_pull', 14],
    }),
  });

  return moves[id];
}

// neither costs power, so a combo can start from far away or bring back whoever slid out of it
export const REDSTORM_PULLS = {
  L4: {
    ...THROW,
    name: 'Hook Pull',
    damage: 8,
    hitstop: 6,
    hitstun: 36,
    hitbox: [4, -36, 66, 30],
    reel: hold('L4', { light: 'L5', heavy: 'K1' }),
  },
  DL: {
    ...THROW,
    name: 'Long Pull',
    startup: 11,
    active: 6,
    recovery: 20,
    damage: 5,
    hitstop: 6,
    hitstun: 40,
    hitbox: [4, -36, 74, 34],
    reel: hold('DL', { light: 'L1', heavy: 'K1' }),
  },
};
