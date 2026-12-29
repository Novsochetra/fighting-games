import { isStone } from '../bosses/stone.js';
import { isOutOfReach } from '../combat/boxes.js';
import { isHovering } from './hover.js';
import { hasFloorToward } from './reach.js';
import { isInside, lies, stepRound } from './step-round.js';
import { nudge, onOneLevel } from './terrain-motion.js';

const SOLID_STATES = new Set(['idle', 'walk', 'run', 'attack', 'hurt', 'charge', 'squat']);

const hasNoFeet = ({ wades, floats, hangs }) => Boolean(wades || floats || hangs);

// whoever wades, floats, hangs in the air, is stone or is on the wing shoves nobody: the fight goes by in front of him or under him;
// one who runs from her light (`spooked`) slips past whoever is in his way; nor is a raider at his post
// (stage/posts.js) shoved off it on a road with `alertPosts` (on its mission)
const isPassedBy = (fighter, road) =>
  hasNoFeet(fighter.def ?? {}) ||
  Boolean(fighter.spooked) ||
  isStone(fighter) ||
  isHovering(fighter) ||
  Boolean(road?.alertPosts && fighter.posted);

function isSolid(fighter, road) {
  return (
    !fighter.airborne &&
    !fighter.entering &&
    SOLID_STATES.has(fighter.state) &&
    !isOutOfReach(fighter) &&
    !isPassedBy(fighter, road)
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

const FOES_APART = 7;
const FRIENDS_APART = 5;

// two raiders stand as far apart as their road asks (`raidersApart` on its mission)
export function gapOfFriends(first, second, { raidersApart = FRIENDS_APART } = {}) {
  return halfBody(first, raidersApart) + halfBody(second, raidersApart);
}

const leastGap = (first, second, road) =>
  first.side === second.side
    ? gapOfFriends(first, second, road)
    : halfBody(first, FOES_APART) + halfBody(second, FOES_APART);

const SHOVE = 1.2;
// where raiders look for places of their own (brains/enemy/places.js) one walks through another to his, and two
// who do stand on one spot drift apart
const DRIFT = 0.3;

// one with his turn, and a bowman who stands in his way
const walksPast = (one, other) =>
  one.hasToken &&
  one.state === 'walk' &&
  other.def?.ranged &&
  other.state !== 'walk' &&
  (other.x - one.x) * one.vx > 0;

function mostPush(first, second, { raidersApart } = {}) {
  if (!raidersApart || first.side !== second.side || first.def?.boss || second.def?.boss) {
    return SHOVE;
  }

  // pushed back he would tread on the spot inside him
  return walksPast(first, second) || walksPast(second, first) ? 0 : DRIFT;
}

// one beating a span down keeps his timber over its boards, so others make way for him; but a raider on
// the walk goes on by, or he would shut the span's end to all of them
const isBraced = ({ move }) => Boolean(move?.breaksSpan);
const isPassing = ({ side, state }) => side === 'enemy' && state === 'walk';
const givesWay = (fighter, from) => !isBraced(fighter) && !(isBraced(from) && isPassing(fighter));

// nobody is pushed half over a drop or into a step on a road where all stand clear of them (`keepsWithin`)
function shove({ terrain, road }, fighter, { from, distance }) {
  if (givesWay(fighter, from) && hasFloorToward(terrain, road, fighter, Math.sign(distance))) {
    nudge(terrain, fighter, distance);
  }
}

function pushApart(terrain, [first, second], road) {
  const minimum = leastGap(first, second, road);
  const dx = second.x - first.x;
  if (Math.abs(dx) >= minimum) {
    return;
  }

  const side = dx === 0 ? randomSide() : Math.sign(dx);
  const distance = side * Math.min(mostPush(first, second, road), (minimum - Math.abs(dx)) / 2);
  shove({ terrain, road }, first, { from: second, distance: -distance });
  shove({ terrain, road }, second, { from: first, distance });
}

const isRaider = ({ side, def }) => side === 'enemy' && !def?.boss;

// a man at his post is walked round there too, though nobody shoves him
const partsAtOnce = (first, second, road) =>
  Boolean(road?.raidersApart) &&
  [first, second].every((one) => isRaider(one) && (isSolid(one, null) || lies(one))) &&
  isInside(first, second, gapOfFriends(first, second, road));

// two heroes of a run for two pass through each other, so neither blocks the other's way
const bothHeroes = (first, second) => first.side === 'player' && second.side === 'player';

// in a line (`crew.line`) one who walks to his place goes by the others
const goesBy = (first, second) =>
  first.side === 'enemy' &&
  second.side === 'enemy' &&
  (first.state === 'walk' || second.state === 'walk');

export function separateFighters(fighters, terrain, road, line) {
  for (let i = 0; i < fighters.length; i++) {
    for (let j = i + 1; j < fighters.length; j++) {
      const first = fighters[i];
      const second = fighters[j];
      if (bothHeroes(first, second) || (line && goesBy(first, second))) {
        continue;
      }

      // a raider down on the road does not shove the hero standing on the bank above it
      if (!onOneLevel(terrain, first, second)) {
        continue;
      }

      if (partsAtOnce(first, second, road)) {
        stepRound(terrain, [first, second], { gap: gapOfFriends(first, second, road), road });
      } else if (isSolid(first, road) && isSolid(second, road)) {
        pushApart(terrain, [first, second], road);
      }
    }
  }
}
