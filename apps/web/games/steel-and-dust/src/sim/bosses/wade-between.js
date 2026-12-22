import { heroNear } from '../coop/heroes.js';

// a hero this near is under his club already
const CLOSE_ENOUGH = 64;

const gapToHero = (game, boss) => heroNear(game, boss.x).x - boss.x;

const inSpan = ([from, until], time) => time >= from && time < until;

// between two blows of one long move he wades for the hero, so his own waves are no safe side
function wadeNearer(game, boss, { wadesBetween }) {
  const gap = gapToHero(game, boss);
  if (Math.abs(gap) > CLOSE_ENOUGH) {
    boss.x += Math.sign(gap) * wadesBetween.pace;
  }
}

// he comes round with the club over his head, where either side of him looks the same
function comeRound(game, boss) {
  const gap = gapToHero(game, boss);
  if (Math.abs(gap) > boss.def.turns.past) {
    boss.facing = gap >= 0 ? 1 : -1;
  }
}

export const WADE_CUES = [
  [
    (move, time) => Boolean(move.wadesBetween?.during.some((span) => inSpan(span, time))),
    wadeNearer,
  ],
  [(move, time) => Boolean(move.wadesBetween?.turnsAt.includes(time)), comeRound],
];
