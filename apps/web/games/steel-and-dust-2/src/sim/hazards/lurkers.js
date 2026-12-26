import { SURFACE } from '../../data/ambush.js';
import { ENEMY_TYPES } from '../../data/enemies/enemy-types.js';
import { PAINTED_THEMES } from '../../art/painted-themes/index.js';
import { overlaps } from '../combat/boxes.js';
import { heroNear } from '../coop/heroes.js';
import { onScreen } from '../fighters/arena-bounds.js';
import { GRAVITY } from '../fighters/physics.js';
import { shake } from '../fx/camera-fx.js';
import { missionOf } from '../stage/mission.js';
import { spawnEnemy, spawnRaiderAt } from '../stage/spawn-enemy.js';
import { claimLeap } from '../stage/crew.js';
import { addBurst } from '../summons/bursts.js';
import { goUnder } from './go-under.js';
import { strikeAsHeLands } from './leap-down.js';
import { landingBeside, waterRowAt } from './water-spots.js';

const REED = { halfWidth: 9, up: 18, down: 6 };
// the fish's strip is a game pixel to each of its own, half as fine as the heroes'
const FISH_SCALE = 2;
const SPLASH_SCALE = 1;

const lurkersOf = (game) => game.projectiles.filter((shot) => shot.kind === 'lurker');

const isSeen = (game, x) => onScreen(game, x, SURFACE.margin) === x;

const hasRoom = (game, x) =>
  lurkersOf(game).every((lurker) => lurker.raider || Math.abs(lurker.x - x) >= SURFACE.room);

// the free spot nearest to the hero of those the wave names, or the first by him with water beside a
// floor to come down on
function pickSpot(game, spots) {
  const heroX = heroNear(game, onScreen(game, 0, 0)).x;
  const near = (x) => Math.abs(x - heroX);
  const tried = spots
    ? [...spots].sort((one, other) => near(one) - near(other))
    : SURFACE.gaps.map((gap) => heroX + gap);

  return tried.find(
    (x) => isSeen(game, x) && hasRoom(game, x) && landingBeside(game.terrain, x, heroX),
  );
}

export function lurkBy(game, { kind, spots = null }) {
  const x = pickSpot(game, spots);
  if (x === undefined) {
    return false;
  }

  goUnder(game, x, { kind, spots });

  return true;
}

function splashOf(game) {
  const theme = PAINTED_THEMES[missionOf(game).theme] ?? {};
  if (theme.clearPools) {
    return 'jadeSplash';
  }

  const silty = game.terrain.floods || theme.siltPools;

  return silty ? 'siltSplash' : 'splash';
}

// up out of the water in a splash, high enough to clear the edge of the floor he comes down on
function burst(game, lurker, { dazed }) {
  const landing = landingBeside(game.terrain, lurker.x, heroNear(game, lurker.x).x);
  if (!landing) {
    walkIn(game, lurker);

    return;
  }

  const height = lurker.y - landing.y + SURFACE.over;
  lurker.rise = { landing, dazed, y: lurker.y, vy: -Math.sqrt(2 * GRAVITY * height) };
  addBurst(game, { sprite: splashOf(game), x: lurker.x, y: lurker.y, scale: SPLASH_SCALE });
  game.io.sfx('splash', false, { x: lurker.x });
  shake(game, 1, 8);
}

// the hero has gone on, or the water has: he comes the way any raider does
function walkIn(game, lurker) {
  const side = lurker.x < heroNear(game, lurker.x).x ? -1 : 1;
  Object.assign(spawnEnemy(game, lurker.raiderKind, side), stillHurt(lurker));
  lurker.dead = true;
}

function ticksToFall({ y, vy, landing }) {
  return (-vy + Math.sqrt(vy * vy + 2 * GRAVITY * Math.max(0, landing.y - y))) / GRAVITY;
}

// one who only went under to come up again (dive-again.js) is as hurt as he was
const stillHurt = ({ hp }) => (hp === undefined ? {} : { hp, hpLag: hp });

// past the edge he is a fighter like any other, in the air and on his way down onto the floor
function comeAshore(game, lurker) {
  const { x, rise } = lurker;
  const raider = spawnRaiderAt(game, lurker.raiderKind, { x, y: rise.y });

  Object.assign(raider, {
    ...stillHurt(lurker),
    airborne: true,
    state: rise.dazed ? 'juggle' : 'air',
    vx: (rise.landing.x - x) / ticksToFall(rise),
    vy: rise.vy,
    dropping: !rise.dazed,
  });
  lurker.raider = raider;
}

function goUp(game, lurker) {
  const { rise } = lurker;
  rise.y += rise.vy;
  rise.vy += GRAVITY;

  if (rise.y <= rise.landing.y - 1) {
    comeAshore(game, lurker);
  }
}

function wait(game, lurker) {
  const row = waterRowAt(game.terrain, lurker.x);
  if (row === null || !isSeen(game, lurker.x)) {
    walkIn(game, lurker);

    return;
  }

  lurker.y = row;
  if (lurker.time === SURFACE.warn - SURFACE.fish) {
    const direction = heroNear(game, lurker.x).x >= lurker.x ? -1 : 1;
    addBurst(game, { sprite: 'reedFish', x: lurker.x, y: row, scale: FISH_SCALE, direction });
    game.io.sfx('splash', false, { x: lurker.x, vol: 0.4 });
  }

  if (lurker.time >= SURFACE.warn && claimLeap(game, ENEMY_TYPES[lurker.raiderKind])) {
    burst(game, lurker, { dazed: false });
  }
}

export function lieInWait(game, lurker) {
  if (lurker.dead) {
    return;
  }

  if (lurker.raider) {
    lurker.dead = strikeAsHeLands(game, lurker.raider);
  } else if (lurker.rise) {
    goUp(game, lurker);
  } else {
    wait(game, lurker);
  }
}

export function flushLurkersIn(game, area) {
  for (const lurker of lurkersOf(game)) {
    const { x, y } = lurker;
    const reed = {
      x: x - REED.halfWidth,
      y: y - REED.up,
      width: REED.halfWidth * 2,
      height: REED.up + REED.down,
    };
    if (!lurker.rise && !lurker.dead && overlaps(area, reed)) {
      burst(game, lurker, { dazed: true });
    }
  }
}
