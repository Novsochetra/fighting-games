import { FX_COLORS } from '../../art/fx-colors.js';
import { BURROW } from '../../data/ambush.js';
import { clamp } from '../../lib/math.js';
import { onScreen } from '../fighters/arena-bounds.js';
import { shake } from '../fx/camera-fx.js';
import { addDust } from '../fx/particles.js';
import { missionOf } from '../stage/mission.js';
import { spawnEnemy, spawnRaiderAt } from '../stage/spawn-enemy.js';
import { groundAt } from '../stage/terrain.js';
import { addBurst } from '../summons/bursts.js';
import { heroNear } from '../coop/heroes.js';

const MARGIN = 12;
// the earth bursting up round a raider is drawn smaller than round the Scorpion Queen
const ERUPTION = { sprite: 'eruption', scale: 0.55 };

// half a mound: all of it lies on its stretch of earth
const HALF = 14;

// a road may have its own earth drawn, a pixel to a world pixel: `mounds`, the strip of the heap and of its `burst`,
// `half` of its width, and the colour of its `dust`
const ownEarth = (game) => (game.stage && missionOf(game).mounds) || null;

const halfOf = (game) => ownEarth(game)?.half ?? HALF;

function keepTo(game, earth, x) {
  const half = halfOf(game);

  return earth ? clamp(x, earth[0] + half, earth[1] - half) : onScreen(game, x, MARGIN);
}

const spray = (game, { x, y, count }) =>
  addDust(game, { x, y, count, color: FX_COLORS[ownEarth(game)?.dust] });

// a raider under the sand: its mound starts where it digs in and works its way after the hero, no further
// than its `earth` goes on a road of stone
export function burrowAt(game, { kind, x: spot, earth }) {
  const x = earth ? keepTo(game, earth, spot) : spot;
  const y = groundAt(game.terrain, x);
  const own = ownEarth(game);

  game.projectiles.push({
    kind: 'mound',
    ...(own && { look: own.heap }),
    raiderKind: kind,
    x,
    y,
    ...(earth && { earth }),
    direction: 1,
    speed: 0,
    side: 'enemy',
    time: 0,
    haltAt: 0,
    eruptAt: 0,
    damage: BURROW.eruptDamage,
    hitTargets: new Set(),
  });
  spray(game, { x, y, count: 6 });
  game.io.sfx('dig', false, { x });
}

function crawl(game, mound) {
  const gap = heroNear(game, mound.x).x - mound.x;

  if (Math.abs(gap) <= BURROW.speed || mound.time >= BURROW.track) {
    mound.haltAt = mound.time;
    return;
  }

  mound.direction = Math.sign(gap);
  mound.x = keepTo(game, mound.earth, mound.x + mound.direction * BURROW.speed);
  mound.y = groundAt(game.terrain, mound.x);
  if (mound.time % 8 === 0) {
    spray(game, { x: mound.x - mound.direction * 6, y: mound.y, count: 1 });
  }
}

// a stop only shakes the mound and sprays sand, so a hero who sees it has time to step away;
// a mound the screen scrolls past is carried along at its edge, so its raider is never lost
function rumble(game, mound) {
  const since = mound.time - mound.haltAt;

  mound.x = keepTo(game, mound.earth, mound.x);
  mound.y = groundAt(game.terrain, mound.x);
  if (since % 11 === 0) {
    spray(game, { x: mound.x, y: mound.y, count: 3 });
    shake(game, 1, 6);
  }

  if (since >= BURROW.rumble) {
    erupt(game, mound);
  }
}

function erupt(game, mound) {
  const { x, y } = mound;
  const raider = spawnRaiderAt(game, mound.raiderKind, { x, y });

  mound.eruptAt = mound.time;
  Object.assign(raider, { airborne: true, state: 'air', vx: 0, vy: BURROW.hopVy });
  // with only the rim of its heap in the picture it walks in from there, or the screen's edge would set it down inside
  raider.entering = onScreen(game, x, MARGIN) !== x;

  const own = ownEarth(game);
  addBurst(game, { ...(own ? { sprite: own.burst, scale: 2 } : ERUPTION), x, y, behind: true });
  spray(game, { x, y, count: 12 });
  shake(game, 3, 12);
  game.io.sfx('eruption', false, { x });
}

// one that cannot leave its earth, and has all of it off the screen
const isLeftBehind = (game, { x, earth }) =>
  Boolean(earth) && onScreen(game, x, -halfOf(game)) !== x;

// the hero has gone on: its raider comes the way any raider does
function walkIn(game, mound) {
  spawnEnemy(game, mound.raiderKind, mound.x < heroNear(game, mound.x).x ? -1 : 1);
  mound.dead = true;
}

export function tunnelMound(game, mound) {
  if (mound.eruptAt) {
    mound.dead = mound.time - mound.eruptAt >= BURROW.eruptTicks;
  } else if (isLeftBehind(game, mound)) {
    walkIn(game, mound);
  } else if (mound.haltAt) {
    rumble(game, mound);
  } else {
    crawl(game, mound);
  }
}
