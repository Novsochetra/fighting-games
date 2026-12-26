import { LANE, SPREAD } from '../../data/gallop-fight.js';
import { heroNear } from '../coop/heroes.js';
import { nudge } from '../fighters/terrain-motion.js';

const DRAWS = new Set(['waiting', 'pulling']);
const STANDS = new Set(['idle', 'walk', 'attack', 'run']);

// how far along the road anybody may go while Balaha stands before the raft or draws it
export function laneEnd({ gallop }) {
  const horse = gallop?.horse;

  return horse && DRAWS.has(horse.mode) ? horse.x - LANE : Infinity;
}

const onDeck = (raft, fighter) =>
  fighter.side === 'enemy' &&
  !fighter.aboard &&
  !fighter.airborne &&
  !fighter.rides &&
  STANDS.has(fighter.state) &&
  fighter.x > raft.x &&
  fighter.x < raft.x + raft.width;

// no two pairs of them keep the same room, or they stand like a fence
const roomFor = ({ maxHp, scale }, i) => SPREAD.apart + ((maxHp * scale + i * 7) % SPREAD.loose);

// one up on the thatch is not in the way of those under it
const onOneDeck = (first, second) => Math.abs(first.y - second.y) < SPREAD.level;

function apart(game, standing) {
  for (let i = 1; i < standing.length; i++) {
    const [first, second] = [standing[i - 1], standing[i]];
    if (onOneDeck(first, second) && second.x - first.x < roomFor(second, i)) {
      nudge(game.terrain, first, -SPREAD.push);
      nudge(game.terrain, second, SPREAD.push);
    }
  }
}

// the turns to strike go to the nearest, or one behind would push at a man in front who backs off;
// the rest hang back in a line, so only one or two stand by the hero
function queue(game, standing) {
  const away = (fighter) => Math.abs(heroNear(game, fighter.x).x - fighter.x);
  const turns = standing.filter((fighter) => fighter.hasToken).length;
  [...standing]
    .sort((first, second) => away(first) - away(second))
    .forEach((fighter, i) => {
      fighter.hasToken = i < turns;
      if (i >= turns) {
        fighter.ai.spacing = SPREAD.first + SPREAD.step * (i - turns);
      }
    });
}

export function spreadRaiders(game, raft) {
  const standing = game.fighters
    .filter((fighter) => onDeck(raft, fighter))
    .sort((first, second) => first.x - second.x);

  apart(game, standing);
  queue(game, standing);
}
