import { heroesOf } from '../coop/heroes.js';

const REACH = 30;

// on the raft, in a jump over it, or in the water by it
const isBy = (hero, raft) => hero.x > raft.x - REACH && hero.x < raft.x + raft.width + REACH;

export const heroAboard = (game, raft) => heroesOf(game).some((hero) => isBy(hero, raft));

export const allAboard = (game, raft) =>
  heroesOf(game).every((hero) => hero.away || hero.out || hero.x > raft.x);
