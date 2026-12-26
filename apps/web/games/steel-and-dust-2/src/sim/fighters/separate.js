import { isStone } from '../bosses/stone.js';
import { isOutOfReach } from '../combat/boxes.js';
import { nudge, onOneLevel } from './terrain-motion.js';

const SOLID_STATES = new Set(['idle', 'walk', 'run', 'attack', 'hurt', 'charge', 'squat']);

// a lion that is stone sits back on its plinth, and the fight goes by in front of it; one who runs from
// her light (`spooked`) slips past whoever is in his way
function isSolid(fighter) {
  return (
    !fighter.airborne &&
    !fighter.def?.wades &&
    !fighter.entering &&
    !fighter.def?.floats &&
    !fighter.spooked &&
    SOLID_STATES.has(fighter.state) &&
    !isOutOfReach(fighter) &&
    !isStone(fighter)
  );
}

function randomSide() {
  return Math.random() < 0.5 ? -1 : 1;
}

// a boss keeps others off most of its body, so nobody stands inside its art; the rest of it may
// overlap, as bodies do in a brawl
const BOSS_BODY_KEPT = 0.75;

function halfBody(fighter, apart) {
  const shape = fighter.def?.boss && fighter.def.hurtShape;

  return shape ? (shape[2] / 2) * BOSS_BODY_KEPT * fighter.scale : apart * fighter.scale;
}

// one beating a span down keeps his timber over its boards, so others make way for him; but a raider on
// the walk goes on by, or he would shut the span's end to all of them
const isBraced = ({ move }) => Boolean(move?.breaksSpan);
const isPassing = ({ side, state }) => side === 'enemy' && state === 'walk';

function push(terrain, fighter, { from, distance }) {
  if (!isBraced(fighter) && !(isBraced(from) && isPassing(fighter))) {
    nudge(terrain, fighter, distance);
  }
}

function pushApart(terrain, first, second) {
  const apart = first.side === second.side ? 5 : 7;
  const minimum = halfBody(first, apart) + halfBody(second, apart);
  const dx = second.x - first.x;
  if (Math.abs(dx) >= minimum) {
    return;
  }

  const side = dx === 0 ? randomSide() : Math.sign(dx);
  const distance = side * Math.min(1.2, (minimum - Math.abs(dx)) / 2);
  push(terrain, first, { from: second, distance: -distance });
  push(terrain, second, { from: first, distance });
}

// two heroes of a run for two pass through each other, so neither blocks the other's way
const bothHeroes = (first, second) => first.side === 'player' && second.side === 'player';

// in a line (`crew.line`) one who walks to his place goes by the others
const goesBy = (first, second) =>
  first.side === 'enemy' &&
  second.side === 'enemy' &&
  (first.state === 'walk' || second.state === 'walk');

export function separateFighters(fighters, terrain, line) {
  for (let i = 0; i < fighters.length; i++) {
    for (let j = i + 1; j < fighters.length; j++) {
      const first = fighters[i];
      const second = fighters[j];
      if (bothHeroes(first, second) || (line && goesBy(first, second))) {
        continue;
      }

      // a raider down on the road does not shove the hero standing on the bank above it
      if (isSolid(first) && isSolid(second) && onOneLevel(terrain, first, second)) {
        pushApart(terrain, first, second);
      }
    }
  }
}
