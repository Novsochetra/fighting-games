import { BOSS_KITS } from '../../data/enemies/boss-kits/index.js';
import { screenEdges } from '../fighters/arena-bounds.js';

// a boss's kit may say how the raiders he calls in behave (`helpers`): kinds there is never more than one
// of (`single`), how far inside the screen they strike from (`strikeFrom`), and for how many ticks one
// who cannot get that far waits (`waits`)
const helpersOf = ({ boss }) =>
  (boss && boss.state !== 'ko' && BOSS_KITS[boss.kind]?.helpers) || null;

const isIn = (game, kind) => game.fighters.some((one) => one.kind === kind && one.state !== 'ko');

export function kindsToCall(game, kinds) {
  const { single = [] } = helpersOf(game) ?? {};

  return kinds.filter((kind) => !(single.includes(kind) && isIn(game, kind)));
}

export const callsNobody = ({ def, move }) => Boolean(def?.fightsAlone || move?.callsNobody);

// through a move of his with `helpersWait` nobody takes a turn at the hero, and all stand further off
export const mustWait = ({ boss }) => Boolean(boss?.move?.helpersWait);

function hasComeIn(game, { x, ai }, { strikeFrom, waits }) {
  const { left, right } = screenEdges(game);
  ai.inFor = (ai.inFor ?? 0) + 1;
  ai.hasComeIn ||= Math.min(x - left, right - x) >= strikeFrom || ai.inFor > waits;

  return ai.hasComeIn;
}

export function helperMayStrike(game, raider) {
  const helpers = helpersOf(game);

  return !helpers || (hasComeIn(game, raider, helpers) && !mustWait(game));
}
