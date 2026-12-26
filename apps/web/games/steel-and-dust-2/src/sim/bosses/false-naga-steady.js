// staggered this long, blow after blow, it takes the next ones standing, till it has answered
const LONGEST = 40;

// and what leads on to another move of its own, as its tail does to its rest, is never broken off
const leadsOn = ({ pool, move }) => Boolean(pool && move?.then);

export const isSteady = (fighter) => leadsOn(fighter) || (fighter.pool?.struck ?? 0) > LONGEST;

export function countStagger({ pool, state, move }) {
  if (state === 'hurt') {
    pool.struck = (pool.struck ?? 0) + 1;
  } else if (move) {
    pool.struck = 0;
  }
}
