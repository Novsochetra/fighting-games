import { AP_COLORS } from '../../art/ap-colors.js';
import { AP_HEIGHT, AP_THORNS } from '../../data/ap.js';
import { startMove } from '../fighters/actions.js';
import { onScreen } from '../fighters/arena-bounds.js';
import { shake } from '../fx/camera-fx.js';
import { fxBetween } from '../fx/fx-random.js';
import { addSparks } from '../fx/particles.js';
import { isBroken, strikeFence } from '../hazards/fences.js';
import { cutRibbon } from './ap-ribbon.js';
import { flyAt, holdStill, steerTo } from './ap-flight.js';

const CANES = 9;
// of the middle of her face
const BEND = { behind: [20, 30], down: [-12, 22] };
// half of her with her hair hanging, and how fast at most she drifts in from the edge of the picture
const WIDE = 44;
const DRIFTS = 1.2;

const between = (x, from, to) => (x - from) * (x - to) < 0;

export const thicketsBetween = (game, from, to) =>
  game.fences
    .filter((fence) => !isBroken(fence) && between(fence.x, from, to))
    .sort((one, other) => Math.abs(one.x - from) - Math.abs(other.x - from));

export const thicketNear = (game, x, reach) =>
  game.fences.find((fence) => !isBroken(fence) && Math.abs(fence.x - x) < reach) ?? null;

// off the bend of the cane behind her head, and away from her: none crosses her pale face
function throwThorns(game, { x, y, facing }, count) {
  for (let i = 0; i < count; i++) {
    game.particles.push({
      kind: 'chunk',
      x: x - facing * fxBetween(game, ...BEND.behind),
      y: y + fxBetween(game, ...BEND.down),
      vx: -facing * fxBetween(game, 0.3, 2.2),
      vy: fxBetween(game, -2.6, -0.6),
      life: 46,
      maxLife: 46,
      color: AP_COLORS.cane[i % 2],
    });
  }
}

// and so does all that `breaks` out where she is caught
function behindHer(game, { x, facing }, breaks) {
  const before = game.particles.length;
  breaks();
  for (const piece of game.particles.slice(before)) {
    piece.x = x - facing * (BEND.behind[0] + Math.abs(piece.x - x));
    piece.vx = -facing * Math.abs(piece.vx);
  }
}

// her ribbon of light is drawn across the canes and tears on them: a blow for the thicket, and three
// seconds for the hero
export function catchOnThorns(game, boss, fence) {
  const direction = boss.facing;
  Object.assign(boss, {
    x: fence.x - direction * AP_THORNS.off,
    y: fence.y - AP_HEIGHT.caught,
  });
  holdStill(boss);

  fence.cooldown = 0;
  const { x, y } = boss;
  behindHer(game, boss, () => {
    strikeFence(game, fence);
    addSparks(game, { x, y, count: 16, color: AP_COLORS.pale, speed: 3 });
  });

  throwThorns(game, boss, CANES);
  shake(game, 3, 12);
  game.io.sfx('apSnag', false, { x: fence.x });

  cutRibbon(boss);
  boss.ai.hung = { x: boss.x, y: boss.y, fence };
  boss.ai.snags = (boss.ai.snags ?? 0) + 1;
  startMove(game, boss, 'apCaught');
}

// blows upon blows wake her: she tears loose before her time once they have cost her enough
function tearsLoose(boss, move, time) {
  if (time === 0) {
    boss.ai.bore = boss.hp;
  }

  const hasBorneEnough = boss.ai.bore - boss.hp >= AP_THORNS.bears * boss.maxHp;
  if (hasBorneEnough && time < move.active) {
    boss.moveTime = move.active;
  }

  return boss.moveTime === move.active;
}

function comeLoose(game, boss) {
  game.io.sfx('apFree', false, { x: boss.x });
  flyAt(boss, AP_HEIGHT.drift);
}

// the thicket takes no other blow while she hangs in it (low-fences.js)
export function hangOnThorns(game, boss, move, time) {
  const { hung } = boss.ai;
  if (tearsLoose(boss, move, time)) {
    comeLoose(game, boss);
    throwThorns(game, boss, CANES);
    return;
  }

  if (time > move.active) {
    return;
  }

  boss.x = hung.x + ((time >> 1) % 3 === 0 ? AP_THORNS.tremble : 0);
  boss.y = hung.y + ((time >> 3) & 1);
  if (time % AP_THORNS.sparksEvery === 0) {
    const at = { x: hung.x, y: hung.y + 8 };
    behindHer(game, boss, () =>
      addSparks(game, { ...at, count: 5, color: AP_COLORS.jade, speed: 1.8 }),
    );
    throwThorns(game, boss, 1);
  }
}

// struck out of the ring of lights she sinks to the ground's reach and hangs there, dazed
export function hangDazed(game, boss, move, time) {
  if (time === 0) {
    flyAt(boss, AP_HEIGHT.caught);
  }

  steerTo(boss, onScreen(game, boss.x, WIDE), { most: DRIFTS });
  if (tearsLoose(boss, move, time)) {
    comeLoose(game, boss);
  }
}
