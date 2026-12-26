import { COLORS } from '../../art/colors.js';
import { missionOf } from '../stage/mission.js';
import { countGuard } from './deck-guard.js';

// over a board, or any shield of a road's own crew, one word stands at a time, or quick blows pile
// theirs up
function sayBlock(game, target, at) {
  const word = { x: at.x, y: at.wordY, text: 'block', color: COLORS.ice, time: 0 };
  if (target.def.woodBoard || missionOf(game).crew) {
    game.floaters = game.floaters.filter((floater) => !floater.oneAtATime);
    word.oneAtATime = true;
  }

  game.floaters.push(word);
}

// a word is drawn twice its size in its first ticks: this one starts past them, over its bearer's head
const SMALL = { time: 3, over: 16 };

// on a small deck a raider says it once for a guard, and never two of them at a time
export function sayGuard(game, target, at) {
  const turned = countGuard(game, target);
  if (turned === null) {
    sayBlock(game, target, at);
    return;
  }

  if (turned === 1) {
    const { time, over } = SMALL;
    const word = { x: target.x, y: at.wordY - over, text: 'block', color: COLORS.ice, time };
    game.floaters = game.floaters.filter(({ text }) => text !== word.text);
    game.floaters.push(word);
  }
}
