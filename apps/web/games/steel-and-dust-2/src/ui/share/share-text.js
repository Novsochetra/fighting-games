import { heroById } from '../../data/heroes.js';
import { missionAtPlace, missionCount } from '../../data/missions/road.js';

export const SHARE_TITLE = 'Steel & Dust 2';

const points = (score) => score.toLocaleString('en-US');

// a road of one mission is told by its name, as "all 1 missions" reads as a mistake
const wholeRoad = (all) =>
  missionCount() === 1 ? missionAtPlace(1).name : `${all} ${missionCount()} missions`;

export function reachedLine(run) {
  return run.cleared
    ? `${wholeRoad('All')} clear!`
    : `Mission ${run.mission}: ${missionAtPlace(run.mission).name}`;
}

export const rankLine = (rank) => (rank ? `#${rank.week} this week online` : '');

const playerLine = (name) => (name ? `by ${name}` : '');

// what goes with the card: what the run did, and a dare
export function shareText(run, rank) {
  const hero = heroById(run.hero).name;
  const what = run.cleared
    ? `I cleared ${wholeRoad('all')} in Steel & Dust 2 as ${hero}`
    : `I reached mission ${run.mission} of Steel & Dust 2 as ${hero}`;
  const place = rank ? `, #${rank.week} on this week's board` : '';

  return `${what} with ${points(run.score)} points${place}. Can you beat me?`;
}

// the words on the card, from the top; the board's copy names who played in place of a rank that
// would soon be out of date there
export function cardWords(run, rank, name) {
  return {
    hero: heroById(run.hero).name,
    score: points(run.score),
    reached: reachedLine(run),
    rank: rankLine(rank),
    player: playerLine(name),
  };
}
