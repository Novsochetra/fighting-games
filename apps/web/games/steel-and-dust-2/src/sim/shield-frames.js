import { wearOf } from '../data/enemies/board-wear.js';

// each frame of a block shows while more than this many of its ticks are still to go
const BLOCK_FRAMES = [7, 4, 0];

// one with a frame for it (`landsFor`) is down in a crouch for so many ticks after a leap
export const isLanding = ({ def, animTime, landedAt }) => animTime - landedAt < def?.landsFor;

export function standingFrame(fighter, sprite) {
  if (isLanding(fighter)) {
    const { airStrip } = fighter.def;

    return [airStrip, sprite.strips[airStrip].frames - 1];
  }

  if (sprite.strips.block && fighter.blockFlash > 0) {
    return ['block', BLOCK_FRAMES.findIndex((over) => fighter.blockFlash > over)];
  }

  return sprite.strips.turn && fighter.turning > 0 ? ['turn', 0] : null;
}

// one whose shield has just broken in his hands reels, and looks at them, for this many ticks
const REELS = 22;

export const isReeling = (fighter, sprite) =>
  Boolean(sprite.strips.reel) && fighter.animTime - fighter.shieldBroke < REELS;

export const lookOf = ({ def, boardHits }) => def?.look ?? (wearOf(boardHits) ? 'worn' : null);
