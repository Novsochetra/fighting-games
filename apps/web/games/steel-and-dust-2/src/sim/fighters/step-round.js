import { STEP_UP, floorBelow, isWall } from '../stage/terrain.js';
import { hasFloorToward } from './reach.js';
import { nudge } from './terrain-motion.js';

// with less than this share of their room between them two are drawn inside one another
const INSIDE = 0.66;
const STEP = 1.5;
// one set back on his way stands this many ticks before he goes on, or he would tread on the spot
const STANDS_FOR = 14;

export const isInside = (first, second, gap) => Math.abs(second.x - first.x) < gap * INSIDE;

const walks = ({ state }) => state === 'walk';
export const lies = ({ state }) => state === 'down' || state === 'getup';
// where he means to go, a wall before him or not
const headingOf = ({ walkDirection = 1, facing }) => walkDirection * facing;
const comesOn = (one) => walks(one) && one.walkDirection !== -1;

// he who walks goes on, before all one whose turn it is and who comes at the hero, and whoever he comes on steps
// round him; but nobody steps back who stands there with a turn of his own
const isPassing = (one, other) =>
  !other.hasToken && (walks(other) ? comesOn(one) && one.hasToken : walks(one));

const standsReady = (one) => one.hasToken && !walks(one);

function hasRoom({ terrain, road }, man, way) {
  const x = man.x + way * STEP;

  return (
    !man.posted &&
    !isWall(terrain, x, man.y) &&
    floorBelow(terrain, x, man.y) - man.y <= STEP_UP &&
    hasFloorToward(terrain, road, man, way)
  );
}

function fallBack(first, second) {
  const heading = headingOf(first);
  const isFirstBehind = (second.x - first.x) * heading > 0;

  return [[isFirstBehind ? first : second, -heading]];
}

function letPass(ground, one, other) {
  const heading = headingOf(one);

  return hasRoom(ground, other, -heading) ? [[other, -heading]] : [[one, heading]];
}

function partWays(first, second) {
  const side = Math.sign(second.x - first.x) || 1;

  return [
    [first, -side],
    [second, side],
  ];
}

const awayFrom = (one, other) => [[other, Math.sign(other.x - one.x) || 1]];

// who has to move, and which way: what the first of these says of the two, whichever of them it speaks of
const MANNERS = [
  // one who lies there is stepped clear of, or over by whoever is on his way
  (_, one, other) => lies(one) && (other.state === 'idle' ? awayFrom(one, other) : []),
  (ground, one, other) => isPassing(one, other) && letPass(ground, one, other),
  (_, one, other) => standsReady(one) && !standsReady(other) && awayFrom(one, other),
];

function stepsOf(ground, first, second) {
  for (const manner of MANNERS) {
    const steps = manner(ground, first, second) || manner(ground, second, first);
    if (steps) {
      return steps;
    }
  }

  const isOneWay = walks(first) && walks(second) && headingOf(first) === headingOf(second);

  return isOneWay ? fallBack(first, second) : partWays(first, second);
}

// two raiders who have come to stand in one another part at once, on a road whose raiders keep apart (`raidersApart`
// on its mission): the slow drift of `separate.js` leaves them in one body for a second
export function stepRound(terrain, [first, second], { gap, road }) {
  const ground = { terrain, road };
  const canStep = ([man, way]) => hasRoom(ground, man, way);
  const meant = stepsOf(ground, first, second);
  const others = meant.map(([man, way]) => [man === first ? second : first, -way]);
  const steps = meant.some(canStep) ? meant.filter(canStep) : others.filter(canStep);

  const short = gap - Math.abs(second.x - first.x);
  const share = Math.min(STEP, short) / Math.max(1, steps.length);

  steps.forEach(([man, way]) => {
    nudge(terrain, man, way * share);
    if (walks(man) && !man.hasToken && way !== headingOf(man)) {
      man.ai.givesWay = STANDS_FOR;
    }
  });
}
