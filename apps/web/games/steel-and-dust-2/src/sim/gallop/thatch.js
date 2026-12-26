import { clamp } from '../../lib/math.js';
import { heroesOf } from '../coop/heroes.js';
import { floorBelow, groundAt } from '../stage/terrain.js';

// how far inside the deck's ends a hero comes down
const INSIDE = 6;

export const isOpenRoof = ({ platforms }, y) => platforms.some((deck) => deck.open && deck.y === y);

// only a hero walks off the end of an `open` roof, where a deck lies under it, and never into the lake
export function walksOffOpenRoof(terrain, fighter, toX) {
  return fighter.side === 'player' && floorBelow(terrain, toX, fighter.y) < groundAt(terrain, toX);
}

const isFalling = ({ airborne, vy }) => airborne && vy >= 0;

// a hero who runs off the thatch would fly past the short deck before it, so he comes down on it;
// one who jumps goes where he jumped
export function landOffThatch(game, gallop, raft) {
  for (const hero of heroesOf(game)) {
    const steps = gallop.offThatch.has(hero) || isOpenRoof(game.terrain, hero.y);

    if (steps && isFalling(hero)) {
      gallop.offThatch.add(hero);
      hero.x = clamp(hero.x, raft.x + INSIDE, raft.x + raft.width - INSIDE);
    } else {
      gallop.offThatch.delete(hero);
    }
  }
}
