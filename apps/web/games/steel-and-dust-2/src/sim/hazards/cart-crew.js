import { BOAT, BOAT_KINDS } from '../../data/boats.js';
import { LOOT_MOTION } from '../../data/loot.js';
import { clamp } from '../../lib/math.js';
import { platformUnder } from '../stage/terrain.js';
import { hasMoored, ridesBoat } from './boat-motion.js';

const MANNED = new Set(['idle', 'walk', 'attack']);
const EDGE = 6;
// a man with a hook keeps to the very end of his stage: the deck's own end holds the hero back, and with him
// any further off the hero could not reach him
const POST = { toes: 4, room: 6 };
const LEAPS_FROM = 12;

// how far a man shifts about the place he rides in
const FIDGET = 3;

const crewOf = (boat) => BOAT_KINDS[boat.kind].crew ?? 1;

const spanOf = ({ x, width, side }, near) =>
  side < 0 ? [x + EDGE, x + width - near] : [x + near, x + width - EDGE];

const postSpan = ({ x, width }) => [x + width - POST.toes - POST.room, x + width - POST.toes];

// a crew stands spread along the stage as far apart as it lets them, or one would be inside another; the first
// aboard at the end that comes alongside, near enough to it to leap across
export function placeOnCart(boat, i) {
  const crew = crewOf(boat);
  if (crew === 1) {
    return boat.x + boat.width / 2;
  }

  const [from, to] = spanOf(boat, LEAPS_FROM);
  const share = i / (crew - 1);

  return from + (to - from) * (boat.side < 0 ? 1 - share : share);
}

// one who fights from his stage stands at its end; whoever walks on there is about to leap across
function holdBack(cart, raider, [from, to]) {
  const x = clamp(raider.x, from, to);
  const isHeld = x !== raider.x && fightsFrom(cart, raider);
  if (isHeld && raider.state === 'walk') {
    raider.state = 'idle';
  }

  raider.ai.isHeld = isHeld;
  raider.x = x;
}

const hasStayed = ({ def, ai }) =>
  ai?.hooks >= def.staysAboard.hooks || ai?.stayed >= def.staysAboard.ticks;

// only the cart next behind the deck is near enough to hook from: from one ahead of the bull's head, or further
// out, he comes across like the rest, as he does once he has stood there long enough
export const fightsFrom = (cart, raider) =>
  Boolean(raider.def?.staysAboard) &&
  cart.side < 0 &&
  cart.berth === 0 &&
  !hasMoored(cart.target) &&
  !hasStayed(raider);

export function keepsToCart(terrain, raider) {
  const deck = platformUnder(terrain, raider.x, raider.y);

  return Boolean(BOAT_KINDS[deck?.kind]?.cart) && fightsFrom(deck, raider);
}

function countStay({ ai, state }) {
  const isHooking = state === 'attack';

  ai.stayed = (ai.stayed ?? 0) + 1;
  ai.hooks = (ai.hooks ?? 0) + (isHooking && !ai.isHooking ? 1 : 0);
  ai.isHooking = isHooking;
}

// a raider who fights from his cart (`staysAboard` on his type) keeps to its stage while he has his
// feet under him; one knocked off it onto the deck fights on there, and once the deck has moored he
// comes ashore after the heroes like the rest
export function keepOnCart(game, cart) {
  for (const raider of game.fighters) {
    if (fightsFrom(cart, raider) && MANNED.has(raider.state) && ridesBoat(cart, raider)) {
      countStay(raider);
      holdBack(cart, raider, postSpan(cart));
    }
  }
}

// while it rolls each of its crew keeps to his own place on the stage, or all of them would crowd its
// near end, one inside another
export function rideInPlace(game, cart) {
  cart.raiders.forEach((raider, i) => {
    if (MANNED.has(raider.state) && ridesBoat(cart, raider)) {
      const place = placeOnCart(cart, i);
      holdBack(cart, raider, [place - FIDGET, place + FIDGET]);
    }
  });

  keepOnCart(game, cart);
}

// how a piece is thrown across: no further than `reach`, or it would roll on over the deck's far end
const HOP = { up: -4, inside: 3, spread: 7, reach: 146 };
const HOP_TICKS = (-2 * HOP.up) / LOOT_MOTION.gravity;
const paceOf = ({ kind, moving }) => (moving ? (BOAT_KINDS[kind].speed ?? BOAT.speed) : 0);

// how far a piece thrown at 1 px a tick goes before it is down again, the air holding it back
const HOP_CARRY =
  (LOOT_MOTION.airDrag * (1 - LOOT_MOTION.airDrag ** HOP_TICKS)) / (1 - LOOT_MOTION.airDrag);

// where on the deck the next piece comes down: that deck walks away from a cart behind it meanwhile, and to
// meet one ahead
function landingOn({ target, side }, i) {
  const inside = HOP.inside + i * HOP.spread;

  return side < 0
    ? target.x + inside + paceOf(target) * HOP_TICKS
    : target.x + target.width - inside;
}

// what lies on a cart that is being left behind is jolted across onto the deck while that is near; the rest
// goes down with it
export function joltLootAcross(game, cart) {
  const lies = ({ x, y, carrier }) =>
    !carrier && y === cart.y && x >= cart.x && x <= cart.x + cart.width;

  game.loot.filter(lies).forEach((piece, i) => {
    const way = landingOn(cart, i) - piece.x;
    if (Math.abs(way) <= HOP.reach) {
      Object.assign(piece, { vx: way / HOP_CARRY, vy: HOP.up, landed: false, rolling: false });
    }
  });
}
