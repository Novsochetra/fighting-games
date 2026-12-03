import { BOAT, BOAT_KINDS, RAIDER_LANE, BOAT_DECK_Y } from '../../data/boats.js';
import { leadHero } from '../coop/heroes.js';
import { screenEdges } from '../fighters/arena-bounds.js';
import { spawnEnemy, spawnRaiderAt } from '../stage/spawn-enemy.js';
import { waterAt } from '../stage/terrain.js';
import { sinkAway } from './boat-wreck.js';
import { nearestConvoyBoat, ridesBoat, sail } from './boat-motion.js';

// it comes alongside in its lane half over the deck's end, its raiders stepping down onto it; a
// second boat on the same side comes alongside the first, its raiders crossing its deck
function alongside({ target, side, width, berth }) {
  const out = width * (berth + 0.5);

  return side < 0 ? target.x - out : target.x + target.width + out - width;
}

function offScreenStart(game, { side, width }) {
  const { left, right } = screenEdges(game);

  return side < 0 ? left - width - BOAT.offScreen : right + BOAT.offScreen;
}

function overLake(game, x, width) {
  const water = waterAt(game.terrain, x);

  return water !== null && Boolean(water.lake) && x + width <= water.to;
}

// a side is open when the boat both starts and comes alongside over the lake: with a pier still on
// screen behind the convoy, it would race in across the pier's deck
function openWater(game, boat) {
  return (
    overLake(game, alongside(boat), boat.width) &&
    overLake(game, offScreenStart(game, boat), boat.width)
  );
}

// the engine boat races in and slows as it comes alongside the deck it makes for, which has already
// sailed on this tick, and lets its raiders off
function raceIn(game, boat) {
  const gap = alongside(boat) - boat.x;
  const slowing = (Math.abs(gap) * BOAT.raceSpeed) / BOAT.dockSlow;
  const speed = Math.min(BOAT.raceSpeed, Math.max(BOAT.speed * 2, slowing));

  sail(game, boat, Math.sign(gap) * Math.min(speed, Math.abs(gap)));
  if (Math.abs(alongside(boat) - boat.x) < 0.5) {
    boat.state = 'docked';
    boat.raiders.forEach((raider) => {
      raider.aboard = null;
    });
  }
}

function waitAlongside(game, boat) {
  const crewed = boat.raiders.some((raider) => ridesBoat(boat, raider));

  sail(game, boat, alongside(boat) - boat.x);
  boat.wait = crewed ? 0 : boat.wait + 1;
  if (boat.wait > BOAT.emptyWait) {
    boat.state = 'leaving';
  }
}

// it takes only its own raiders away: anyone else on its deck is left where they stand, and drops
function raceAway(game, boat) {
  const { left, right } = screenEdges(game);
  const crew = (fighter) => boat.raiders.includes(fighter);

  sail(game, boat, boat.side * BOAT.raceSpeed, crew);
  boat.gone = boat.x > right + BOAT.offScreen || boat.x + boat.width < left - BOAT.offScreen;
  if (boat.gone) {
    const { platforms } = game.terrain;
    platforms.splice(platforms.indexOf(boat), 1);
  }
}

const STATES = { racing: raceIn, docked: waitAlongside, leaving: raceAway, sinking: sinkAway };

export function updateRaiderBoat(game, boat) {
  boat.cooldown = Math.max(0, (boat.cooldown ?? 0) - 1);
  STATES[boat.state](game, boat);
}

function berthsTaken(game, target, side) {
  return game.boats.filter((boat) => boat.target === target && boat.side === side).length;
}

// a boat due alongside a deck by the bank, or in from a side where a pier is, comes in on the
// other side instead
function planRaiderBoat(game, target, side) {
  const { width } = BOAT_KINDS.speedboat;
  const y = BOAT_DECK_Y - RAIDER_LANE;
  const plan = { kind: 'speedboat', y, width, target, state: 'racing', wait: 0, afloat: true };
  const near = { ...plan, side, berth: berthsTaken(game, target, side) };

  return openWater(game, near)
    ? near
    : { ...plan, side: -side, berth: berthsTaken(game, target, -side) };
}

// a raider due in on the lake comes in standing in an engine boat from its side of the screen,
// free of the screen's edges until the boat is alongside
export function launchRaiderBoat(game, { kind, side }) {
  const target = nearestConvoyBoat(game, leadHero(game).x);
  if (!target) {
    spawnEnemy(game, kind, side);
    return;
  }

  const boat = planRaiderBoat(game, target, side);
  boat.x = offScreenStart(game, boat);

  const raider = spawnRaiderAt(game, kind, { x: boat.x + boat.width / 2, y: boat.y });
  boat.raiders = [raider];
  raider.aboard = boat;
  game.boats.push(boat);
  game.terrain.platforms.push(boat);
}
