import { groundAt, waterAt } from '../../src/sim/stage/terrain.js';
import { tick } from '../../src/sim/tick.js';
import { clearedZone } from './beng-mealea-route.js';
import { stand } from './ride-game.js';
import { press, release } from './test-game.js';

const RUN_UP = 48;
const EVERY = 8;
// he squats a moment before he is off
const SQUAT = 8;
const LONGEST_JUMP = 90;

const spansX = (deck, x) => x >= deck.x && x <= deck.x + deck.width;

function jumpFrom(game, { x, y }, direction) {
  const hero = game.player;
  game.fighters = [hero];
  stand(game, hero, x);
  Object.assign(hero, { y, airDashUsed: false });
  Object.assign(game, { arena: null, camera: { ...game.camera, x: x - 192 } });
  Object.assign(game.input.held, { left: direction < 0, right: direction > 0 });
  press(game, 'jump');

  for (let i = 0; i < LONGEST_JUMP && (i < SQUAT || hero.airborne); i++) {
    tick(game);
  }

  release(game, 'jump');
  Object.assign(game.input.held, { left: false, right: false });
}

// where a hero may jump at the deck from: the ground, or a deck he is known to get onto, over or under it
function footings(game, deck, reached) {
  const spots = [];
  for (let x = deck.x - RUN_UP; x <= deck.x + deck.width + RUN_UP; x += EVERY) {
    const onDecks = reached.filter((one) => spansX(one, x)).map(({ y }) => ({ x, y }));
    const onGround = waterAt(game.terrain, x) ? [] : [{ x, y: groundAt(game.terrain, x) }];
    spots.push(...onDecks, ...onGround);
  }

  return spots.filter(({ y }) => y !== deck.y);
}

function isLandedOn(game, deck, reached) {
  const hero = game.player;

  return footings(game, deck, reached).some((spot) =>
    [0, 1, -1].some((direction) => {
      jumpFrom(game, spot, direction);

      return !hero.airborne && hero.y === deck.y && spansX(deck, hero.x);
    }),
  );
}

// the decks of a zone no hero can get onto with a player's own jump, from the ground or from any deck
// he does get onto
export function decksOutOfReach(scene) {
  const { zone } = clearedZone(scene);
  const inZone = ({ x }) => x >= zone.left && x < zone.right;
  let left = clearedZone(scene).game.terrain.platforms.filter(inZone);
  const reached = [];
  for (let found = true; found;) {
    const landed = left.filter((deck) => isLandedOn(clearedZone(scene).game, deck, reached));
    left = left.filter((deck) => !landed.includes(deck));
    reached.push(...landed);
    found = landed.length > 0;
  }

  return left.map(({ kind, x, y }) => `${kind} at ${x - zone.left}, ${184 - y} up`);
}
