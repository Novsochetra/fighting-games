import { GROUND_Y } from '../../src/config.js';
import { FENCE } from '../../src/data/lake-hazards.js';
import { heroesOf, inputOf } from '../../src/sim/coop/heroes.js';
import { floorBelow } from '../../src/sim/stage/terrain.js';
import { tick } from '../../src/sim/tick.js';
import { stand } from './ride-game.js';
import { createZoneWalker, letGo } from './zone-walk.js';

const LOOK_AHEAD = 14;
const STEP_UP = 8;
const JUMP_UP = 32;

// what his next step meets: a rise he must jump, or a fall, which one on the low way just takes
function mustJump(game, hero, { direction, low }) {
  const spot = hero.x + direction * LOOK_AHEAD;
  const ahead = floorBelow(game.terrain, spot, hero.y - (low ? 0 : JUMP_UP));
  const rise = hero.y - ahead;

  return low ? rise > STEP_UP : Math.abs(rise) > STEP_UP;
}

// he jumps as high as he can, and on the low way lets himself drop where the road ends
function hold(game, direction, low, hero = game.player) {
  const { held, pressed } = inputOf(game, hero);
  Object.assign(held, { right: direction > 0, left: direction < 0 });
  pressed.jump = !hero.airborne && mustJump(game, hero, { direction, low });
  held.jump = pressed.jump || (hero.airborne && hero.vy < 0);
}

export const {
  mission: PREAH_KHAN,
  zoneOf,
  openZone,
  clearedZone,
  walk,
  walkZone,
} = createZoneWalker('preahKhan', { hold, limit: 4000 });

// a thrower fights from further off than a blade, and a step lower or higher is a hop away
const NEAR = [90, 56];
const isNear = (hero, { x, y }) =>
  Math.abs(x - hero.x) <= NEAR[0] && Math.abs(y - hero.y) <= NEAR[1];

const isEnemy = ({ side }) => side === 'enemy';

// a raider who has come close to one of them is out
function takeOutThoseNear(game, heroes) {
  const come = game.fighters.filter(
    (one) => isEnemy(one) && heroes.some((hero) => isNear(hero, one)),
  );
  game.fighters = game.fighters.filter((one) => !come.includes(one));

  return come.map(({ kind }) => kind);
}

// more than one raider is up or due; the last one never holds a wave back
function isFighting(game) {
  const up = game.fighters.filter((one) => isEnemy(one) && !one.posted);

  return up.length > 1 || game.stage.spawnQueue.length > 0;
}

// they go through a zone unhurt: who is left never reached them. They stand still while there is a fight, or `run` on
// whatever is behind them
export function meetZone(
  index,
  { from = 24, low = false, limit = 9000, run = false, partner } = {},
) {
  const { game, zone } = openZone(index, { partner });
  const heroes = heroesOf(game);
  heroes.forEach((hero, i) => stand(game, hero, zone.left + from - i * 20));
  const met = [];

  for (let i = 0; i < limit && game.stage.zoneIndex === index && !game.stage.exit; i++) {
    heroes.forEach((hero) => Object.assign(hero, { hp: hero.maxHp }));
    game.fences.forEach((fence) => Object.assign(fence, { hits: FENCE.hits }));
    met.push(...takeOutThoseNear(game, heroes));

    const waits = !run && isFighting(game);
    heroes.forEach((hero) =>
      waits ? letGo({ input: inputOf(game, hero) }) : hold(game, 1, low, hero),
    );
    tick(game);
  }

  return { game, met, left: game.fighters.filter(isEnemy) };
}

// how high he stands at a spot on his way there
export function riseAt(index, spot, how) {
  const { game } = walkZone(index, { from: 24, to: spot, ...how });

  return GROUND_Y - game.player.y;
}
