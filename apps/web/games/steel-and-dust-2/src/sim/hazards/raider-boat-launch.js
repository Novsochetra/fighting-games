import { BOAT_KINDS, RAIDER_LANE } from '../../data/boats.js';
import { lastOf } from '../../lib/lists.js';
import { leadHero } from '../coop/heroes.js';
import { spawnEnemy, spawnRaiderAt } from '../stage/spawn-enemy.js';
import { currentZone } from '../stage/mission.js';
import { nearestConvoyBoat } from './boat-motion.js';
import { takeNiche, withNiches } from './boat-niches.js';
import { decksOf, roofed } from './boat-roofs.js';
import { placeOnCart } from './cart-crew.js';
import { cartHasRoom, cartStart, isCart, keepsBerth } from './cart-places.js';
import { callBack } from './ox-carts.js';
import { offScreenStart, openWater } from './raider-boat-berths.js';

const berthsTaken = (game, target, side) =>
  game.boats.filter((boat) => boat.target === target && boat.side === side && keepsBerth(boat))
    .length;

// the kind of the cart one more would come up behind: the last of its row, or the last that came
function cartBefore(game, { target, side }) {
  const row = game.boats
    .filter((boat) => boat.target === target && boat.side === side && keepsBerth(boat))
    .sort((first, second) => first.berth - second.berth);

  return lastOf(row)?.kind ?? target.lastCart;
}

// the raiders' boats on a lake: their engine boat, the zone's own (`raiderBoat`) or the wave's
// (`boatIn`'s second), a kind, or the one from behind and the one from ahead; a list of them for
// either is taken in turn by the boats that lie side by side, and by ox-carts so that no two alike follow each other
function raiderKind(game, { target, side, wanted, berth }) {
  const kinds = [wanted ?? currentZone(game)?.raiderBoat ?? 'speedboat'].flat();
  const fromSide = [side < 0 ? kinds[0] : lastOf(kinds)].flat();

  const turn = isCart({ kind: fromSide[0] })
    ? fromSide.indexOf(cartBefore(game, { target, side })) + 1
    : berth;

  return fromSide[turn % fromSide.length];
}

function planFrom(game, { target, side, wanted }) {
  const berth = berthsTaken(game, target, side);
  const kind = raiderKind(game, { target, side, wanted, berth });
  const { width, alone, lane = RAIDER_LANE } = BOAT_KINDS[kind];
  const place = { target, side, berth: alone ? 0 : berth };
  const boat = { kind, y: target.y - lane, width, ...place };

  return { ...boat, state: 'racing', wait: 0, afloat: true, ...(target.dry && { dry: true }) };
}

// a boat due alongside a deck by the bank, or in from a side where a pier is, comes in on the
// other side instead
function planRaiderBoat(game, due) {
  const near = planFrom(game, due);
  const open = isCart(near) ? cartHasRoom : openWater;

  return open(game, near) ? near : planFrom(game, { ...due, side: -due.side });
}

// the rest of a wave that is due in from the same side comes along in a boat that is `alone` there,
// as many as it has room for, so it comes in full, with every seat taken
function wholeCrew(game, { kind, plan }) {
  const { crew = 1, alone } = BOAT_KINDS[plan.kind];
  if (!alone) {
    return { crew: [kind], seats: crew };
  }

  const comesToo = ({ ambush, side, boat: wanted }) =>
    ambush === 'boat' &&
    planRaiderBoat(game, { target: plan.target, side, wanted }).side === plan.side;
  const along = game.stage.spawnQueue.filter(comesToo).slice(0, crew - 1);
  game.stage.spawnQueue = game.stage.spawnQueue.filter((next) => !along.includes(next));

  return { crew: [kind, ...along.map((next) => next.kind)], seats: along.length + 1 };
}

// a boat on its way in with room on it still takes the next raider due in from its side
const boatWithRoom = (game, { target, side }) =>
  game.boats.find(
    (boat) =>
      boat.state === 'racing' &&
      boat.target === target &&
      boat.side === side &&
      boat.raiders.length < boat.seats,
  );

// a crew stands spread along the deck or on its kind's own `seats`, the first aboard at the end that
// comes alongside; on a roofed boat the first rides in up on her roof
function placeAboard(boat) {
  if (isCart(boat)) {
    return { x: placeOnCart(boat, boat.raiders.length), y: boat.y };
  }

  const [roof] = boat.roofs ?? [];
  const onDeck = boat.raiders.length - (roof ? 1 : 0);
  if (onDeck < 0) {
    return { x: roof.x + roof.width / 2, y: roof.y };
  }

  const share = BOAT_KINDS[boat.kind].seats?.[onDeck] ?? (onDeck + 0.5) / boat.seats;

  return { x: boat.x + boat.width * (boat.side < 0 ? 1 - share : share), y: boat.y };
}

function board(game, boat, kind) {
  const raider = spawnRaiderAt(game, kind, placeAboard(boat));
  boat.raiders.push(raider);
  raider.aboard = boat;
  takeNiche(boat, raider);
}

// a raider due in on the lake comes in standing in an engine boat from its side of the screen,
// free of the screen's edges until the boat is alongside
export function launchRaiderBoat(game, { kind, side, boat: wanted }) {
  const target = nearestConvoyBoat(game, leadHero(game).x);
  if (!target) {
    spawnEnemy(game, kind, side);
    return;
  }

  const due = { target, side, wanted };
  const planned = planRaiderBoat(game, due);
  const plan = callBack(game, planned) ? planRaiderBoat(game, due) : planned;
  const roomy = boatWithRoom(game, plan);
  if (roomy) {
    board(game, roomy, kind);
    return;
  }

  const { crew, seats } = wholeCrew(game, { kind, plan });
  const startOf = isCart(plan) ? cartStart : offScreenStart;
  const boat = withNiches(roofed({ ...plan, x: startOf(game, plan), raiders: [], seats }));
  crew.forEach((one) => board(game, boat, one));
  game.boats.push(boat);
  target.lastCart = isCart(plan) ? plan.kind : null;
  game.terrain.platforms.push(...decksOf(boat));
}
