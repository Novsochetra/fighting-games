import { BOAT, BOAT_KINDS } from '../../data/boats.js';
import { screenEdges } from '../fighters/arena-bounds.js';
import { keepRow } from './astern.js';
import { placeNiches } from './boat-niches.js';
import { sinkAway } from './boat-wreck.js';
import { sail, standsAboard } from './boat-motion.js';
import { takeDecks } from './boat-roofs.js';
import { isCart } from './cart-places.js';
import { founder } from './founder.js';
import { CART_STATES } from './ox-carts.js';
import { berthX, offScreenStart, openWater, overLake } from './raider-boat-berths.js';
import { sailOff } from './sail-off.js';

const raceSpeedOf = ({ kind }) => BOAT_KINDS[kind].speed ?? BOAT.raceSpeed;

// a boat that is `alone` on its side lies off the screen until the one that came in there before it
// is gone
function waitsItsTurn(game, boat) {
  const before = game.boats.slice(0, game.boats.indexOf(boat));

  return (
    Boolean(BOAT_KINDS[boat.kind].alone) &&
    before.some((other) => other.raiders && other.side === boat.side && !other.gone)
  );
}

function lieOff(game, boat) {
  boat.side = openWater(game, boat) ? boat.side : -boat.side;
  sail(game, boat, offScreenStart(game, boat) - boat.x);
}

// the boat races in and slows as it comes alongside the deck it makes for, which has already
// sailed on this tick, and lets its raiders off
function raceIn(game, boat) {
  if (waitsItsTurn(game, boat)) {
    lieOff(game, boat);
    return;
  }

  const { raceSpeed = raceSpeedOf(boat) } = BOAT_KINDS[boat.kind];
  const berth = berthX(game, boat);
  const gap = berth - boat.x;
  const slowing = (Math.abs(gap) * raceSpeed) / BOAT.dockSlow;
  const speed = Math.min(raceSpeed, Math.max(BOAT.speed * 2, slowing));

  sail(game, boat, Math.sign(gap) * Math.min(speed, Math.abs(gap)));
  keepRow(game, boat, gap);
  if (Math.abs(berth - boat.x) < 0.5) {
    boat.state = 'docked';
    boat.raiders.forEach((raider) => {
      raider.aboard = null;
    });
  }
}

// a poled boat is brought up into a berth left empty between it and the deck, or its men would stand
// over open water with no way across
function closeUp(game, boat) {
  if (!BOAT_KINDS[boat.kind].poled) {
    return berthX(game, boat) - boat.x;
  }

  const sameSide = ({ target, side, berth }) =>
    target === boat.target && side === boat.side && berth < boat.berth;
  boat.berth = Math.min(boat.berth, game.boats.filter(sameSide).length);
  const gap = berthX(game, boat) - boat.x;

  return Math.sign(gap) * Math.min(raceSpeedOf(boat), Math.abs(gap));
}

// a poled boat waits while anybody at all stands on it, so a raider crossing it from a boat further
// out is never left standing over open water as it goes
const keptBy = (game, boat) => (BOAT_KINDS[boat.kind].poled ? game.fighters : boat.raiders);

// a boat that brought the wall's soldiers (`stays`) waits until the last of them has gone home
const isCrewed = (game, boat) =>
  BOAT_KINDS[boat.kind].stays
    ? boat.raiders.some((raider) => !raider.removed)
    : keptBy(game, boat).some((fighter) => standsAboard(boat, fighter));

// how an empty boat goes: an engine boat races off, and one poled over founders, or is seen off over
// clear water (`sailsOff`)
function goingOf({ poled, sailsOff }) {
  if (!poled) {
    return 'leaving';
  }

  return sailsOff ? 'sailingOff' : 'foundering';
}

function waitAlongside(game, boat) {
  sail(game, boat, closeUp(game, boat));
  boat.wait = isCrewed(game, boat) ? 0 : boat.wait + 1;
  if (boat.wait > BOAT.emptyWait) {
    boat.state = goingOf(BOAT_KINDS[boat.kind]);
  }
}

// back the way it came, or for a poled boat with a landing there, on past the deck it lay at
function wayOut(game, boat) {
  const { left, right } = screenEdges(game);
  const clear = overLake(game, boat.side < 0 ? left - boat.width : right, boat.width);

  return BOAT_KINDS[boat.kind].poled && !clear ? -boat.side : boat.side;
}

// it takes only its own raiders away: anyone else on its deck is left where they stand, and drops
function raceAway(game, boat) {
  const { left, right } = screenEdges(game);
  const crew = (fighter) => boat.raiders.includes(fighter);
  boat.away ??= BOAT_KINDS[boat.kind].fallsBack ? -1 : wayOut(game, boat);

  sail(game, boat, boat.away * (BOAT_KINDS[boat.kind].leaveSpeed ?? raceSpeedOf(boat)), crew);
  boat.gone = boat.x > right + BOAT.offScreen || boat.x + boat.width < left - BOAT.offScreen;
  if (boat.gone) {
    takeDecks(game, boat);
  }
}

const STATES = {
  racing: raceIn,
  docked: waitAlongside,
  leaving: raceAway,
  foundering: founder,
  sailingOff: sailOff,
  sinking: sinkAway,
};

export function updateRaiderBoat(game, boat) {
  boat.cooldown = Math.max(0, (boat.cooldown ?? 0) - 1);
  (isCart(boat) ? CART_STATES : STATES)[boat.state](game, boat);
  placeNiches(boat);
}
