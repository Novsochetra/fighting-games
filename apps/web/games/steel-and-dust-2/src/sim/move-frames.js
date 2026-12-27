import { ENEMY_SPRITES } from '../data/enemies/enemy-sprites.js';
import { lastFrame, timelineFrame } from './strip-play.js';

// a move plays the strip it names, or the one named as it is, or the attack strip
function stripForMove(sprite, move) {
  const own = move.strip ?? move.id;

  return sprite.strips[own] ? own : 'attack';
}

// a rush with its own strip (a lunge or a charge) keeps running through it; other strikes hold
function activeFrame({ move, moveTime }, { name, strike, last }) {
  if (!move.sustain || name === 'attack') {
    return strike;
  }

  return strike + (((moveTime - move.startup) >> 2) % (last - strike + 1));
}

// wind-up frames lead to the strike frame, which holds while the hitbox is out
export function moveFrame(sprite, move, moveTime) {
  const name = stripForMove(sprite, move);
  if (move.frameAt && name === (move.strip ?? move.id)) {
    return [name, timelineFrame(move, moveTime)];
  }

  const strike = sprite.strips[name].strike ?? 0;
  if (moveTime < move.startup) {
    return [name, Math.floor((moveTime / move.startup) * strike)];
  }

  if (moveTime < move.startup + move.active) {
    return [name, activeFrame({ move, moveTime }, { name, strike, last: lastFrame(sprite, name) })];
  }

  const recovered = (moveTime - move.startup - move.active) / move.recovery;
  const last = lastFrame(sprite, name);

  return [name, Math.min(last, strike + 1 + Math.floor(recovered * (last - strike)))];
}

// a raider may draw a move from a strip of its own, and a road may time it otherwise (`timelines`)
export function drawnMove({ def, move, timelines }) {
  const strip = def?.strips?.[move.id];
  const times = timelines?.[move.id];
  if (!strip && !times) {
    return move;
  }

  return { ...move, ...times, ...(strip && { strip }) };
}

// the frame a boss's move draws on tick `time` of it, for a cue played on that tick
export function moveFrameAt(fighter, time) {
  return moveFrame(ENEMY_SPRITES[fighter.def.sprite], drawnMove(fighter), time);
}
