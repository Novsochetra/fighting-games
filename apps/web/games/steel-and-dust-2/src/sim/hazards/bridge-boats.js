import { BRIDGE_BOAT_KINDS, BRIDGE_BOATS as BOATS } from '../../data/bridge-boats.js';
import { heroNear } from '../coop/heroes.js';
import { screenEdges } from '../fighters/arena-bounds.js';
import { GRAVITY } from '../fighters/physics.js';
import { spawnEnemy, spawnRaiderAt } from '../stage/spawn-enemy.js';
import { groundAt } from '../stage/terrain.js';
import { strikeAsHeLands } from './leap-down.js';

const { width: WIDTH, seats: SEATS } = BRIDGE_BOAT_KINDS[BOATS.kind];

export const createBridgeBoats = () => ({ bridgeBoats: [] });

// where a man stands on the deck; a boat in from the right is turned round, and its seats with it
export function seatX({ x, side }, seat) {
  return x + (side > 0 ? WIDTH - SEATS[seat] : SEATS[seat]);
}

function offScreenX(game, side) {
  const { left, right } = screenEdges(game);

  return side < 0 ? left - WIDTH - BOATS.offScreen : right + BOATS.offScreen;
}

// the first boat comes from ahead, where the hero looks, the second from behind him
function launch(game, moorAt, index) {
  const side = index % 2 ? -1 : 1;
  const boat = {
    index,
    side,
    moorAt,
    x: offScreenX(game, side),
    state: 'mustering',
    time: 0,
    crew: [],
    landing: [],
  };
  game.bridgeBoats.push(boat);

  return boat;
}

// the `slot`-th raider of a wave goes aboard the boat his pair is in, moored at one of `spots`; a
// wave with more men than seats, or one whose boat has gone in without him, walks the rest in
export function boardBridgeBoat(game, { kind, slot, side, spots }) {
  const index = Math.floor(slot / SEATS.length);
  const waiting = game.bridgeBoats.find(
    (boat) => boat.index === index && boat.state === 'mustering',
  );
  const boat = waiting ?? (slot % SEATS.length === 0 && spots[index] !== undefined);
  if (!boat) {
    spawnEnemy(game, kind, side);
    return;
  }

  const { crew } = waiting ?? launch(game, spots[index], index);
  crew.push({ kind, seat: crew.length, leap: null });
}

function moveTo(boat, state) {
  Object.assign(boat, { state, time: 0 });
}

function muster(game, boat) {
  boat.x = offScreenX(game, boat.side);
  if (boat.time >= BOATS.muster) {
    moveTo(boat, 'racing');
    game.io.sfx('splash', false, { x: boat.x, vol: 0.5 });
  }
}

function comeAlongside(game, boat) {
  const gap = boat.moorAt - boat.x;
  const pace = Math.min(BOATS.speed, Math.max(0.5, (Math.abs(gap) * BOATS.speed) / BOATS.slow));

  boat.x += Math.sign(gap) * Math.min(pace, Math.abs(gap));
  if (boat.x === boat.moorAt) {
    moveTo(boat, 'docked');
    game.io.sfx('creak', false, { x: boat.x });
  }
}

function leapUp(game, boat, man) {
  const x = seatX(boat, man.seat);
  const floor = groundAt(game.terrain, x);
  const height = BOATS.deckY - floor + BOATS.over;

  man.leap = {
    x,
    y: BOATS.deckY,
    vx: heroNear(game, x).x >= x ? 0.4 : -0.4,
    vy: -Math.sqrt(2 * GRAVITY * Math.max(BOATS.over, height)),
    floor,
  };
}

// past the edge he is a fighter like any other, in the air and on his way down
function goUp(game, boat, man) {
  const { leap } = man;
  leap.x += leap.vx;
  leap.y += leap.vy;
  leap.vy += GRAVITY;
  if (leap.y >= leap.floor) {
    return;
  }

  const raider = spawnRaiderAt(game, man.kind, leap);
  Object.assign(raider, {
    airborne: true,
    state: 'air',
    vx: leap.vx,
    vy: leap.vy,
    dropping: true,
  });
  boat.landing.push(raider);
  boat.crew = boat.crew.filter((one) => one !== man);
}

function landCrew(game, boat) {
  const due = (boat.time - BOATS.first) / BOATS.between;
  for (const man of boat.crew.slice()) {
    if (man.leap) {
      goUp(game, boat, man);
    } else if (due >= man.seat) {
      leapUp(game, boat, man);
    }
  }

  if (!boat.crew.length && boat.time > BOATS.first + SEATS.length * BOATS.between + BOATS.wait) {
    moveTo(boat, 'leaving');
  }
}

function goOff(game, boat) {
  const { left, right } = screenEdges(game);

  boat.x += boat.side * BOATS.leave;
  boat.gone = boat.x > right + BOATS.offScreen || boat.x + WIDTH < left - BOATS.offScreen;
}

const STATES = { mustering: muster, racing: comeAlongside, docked: landCrew, leaving: goOff };

export function updateBridgeBoats(game) {
  if (!game.bridgeBoats.length) {
    return;
  }

  for (const boat of game.bridgeBoats) {
    boat.time++;
    STATES[boat.state](game, boat);
    boat.landing = boat.landing.filter((raider) => !strikeAsHeLands(game, raider));
  }

  game.bridgeBoats = game.bridgeBoats.filter((boat) => !boat.gone);
}

// men still on the river, whom the fight has yet to see off
export const crewsAfloat = (game) =>
  (game.bridgeBoats ?? []).reduce((count, { crew }) => count + crew.length, 0);
