import { FX_COLORS } from '../../art/fx-colors.js';
import { FALLING_BLOCK } from '../../data/falling-blocks.js';
import { POOL_LEVEL, isUnderShallows } from '../../data/missions/moats.js';
import { STONE_HIT } from '../../data/towers.js';
import { pinUnder } from '../bosses/pinned.js';
import { applyHit } from '../combat/apply-hit.js';
import { hurtBox, overlaps } from '../combat/boxes.js';
import { leadHero } from '../coop/heroes.js';
import { shake } from '../fx/camera-fx.js';
import { shedCrumbs } from '../fx/block-fx.js';
import { addDust, addSparks } from '../fx/particles.js';
import { missionOf } from '../stage/mission.js';
import { addPoolSplash } from '../summons/splashes.js';
import { hazardAttacker } from './hazard-attacker.js';

// where a block's foot hangs: one that stays in the grip of a root, a dripstone by its own length, any
// other in the ceiling or on the prop under it
export const hangsAt = (block) =>
  block.ceiling + (block.hang ?? (block.stays && !block.propped ? FALLING_BLOCK.held : 0));

export function createFallingBlocks(blocks = []) {
  return blocks.map((block) => ({ ...block, state: 'hanging', time: 0, y: hangsAt(block) }));
}

export const blockSize = (block) => (block.stays ? FALLING_BLOCK.stays : FALLING_BLOCK.shatter);

// [width, height] of the step it leaves
export const stepOf = (block) => block.size ?? [blockSize(block), blockSize(block)];

const warnTicks = ({ warn, stays }) =>
  warn ?? (stays ? FALLING_BLOCK.warnStays : FALLING_BLOCK.warn);

// a block strikes the road either side of where it lands, wider for one a prop held (`reach`)
function strikeArea(block) {
  const { height } = FALLING_BLOCK;
  const halfWidth = block.reach ?? FALLING_BLOCK.halfWidth;

  return { x: block.x - halfWidth, y: block.floor - height, width: halfWidth * 2, height };
}

// a raider caught is the hero's hit, as a tower stone's is; the hero caught is knocked down
function strike(game, block, target) {
  const hero = target.side === 'player';
  const attacker = hazardAttacker(
    { x: block.x, direction: target.x < block.x ? -1 : 1, side: hero ? 'enemy' : 'player' },
    hero ? 'none' : 'axe',
  );
  const move = hero ? STONE_HIT.hero : STONE_HIT.raider;

  if (applyHit(game, { attacker, target, move, x: target.x, y: target.y - 16 }) && !hero) {
    pinUnder(game, target);
  }
}

function endOf(block) {
  if (block.stays) {
    return 'landed';
  }

  return block.propped ? 'rested' : 'gone';
}

// on a road with a splash of its own (`poolSplash` on its mission) that one, over the load
function splash(game, { x }) {
  const { poolSplash } = missionOf(game);
  if (poolSplash) {
    addPoolSplash(game, poolSplash.load, x);
    return;
  }

  addSparks(game, { x, y: POOL_LEVEL, count: 16, color: FX_COLORS.foam, speed: 2.6 });
}

// dust from the floor, or a splash where the floor is under a pool's water
function burst(game, block) {
  if (isUnderShallows(missionOf(game), block)) {
    splash(game, block);
    game.io.sfx('splash', false, { x: block.x });

    return;
  }

  addDust(game, {
    x: block.x,
    y: block.floor,
    count: block.stays ? 10 : 6,
    color: FX_COLORS[block.dust ?? 'rootDust'],
  });
  game.io.sfx(block.stays ? 'heavy' : 'break', false, { x: block.x });
}

// one that stays becomes a step, a deck as wide as it is, on the floor it landed on
function land(game, block) {
  for (const target of game.fighters.slice()) {
    const body = hurtBox(target);
    if (body && !target.entering && overlaps(strikeArea(block), body)) {
      strike(game, block, target);
    }
  }

  burst(game, block);
  shake(game, block.stays ? 4 : 2, 10);

  Object.assign(block, { state: endOf(block), y: block.floor });
  if (block.state === 'gone') {
    block.fellAt = game.tickCount;
  }

  if (block.crumbs) {
    shedCrumbs(game, block);
  }

  if (block.stays) {
    const [width, height] = stepOf(block);
    game.terrain.platforms.push({
      x: block.x - width / 2,
      y: block.floor - height,
      width,
      kind: 'fallenBlock',
    });
  }
}

function fall(game, block) {
  block.time++;
  block.y = Math.min(
    block.floor,
    hangsAt(block) + 0.5 * FALLING_BLOCK.gravity * block.time * block.time,
  );

  if (block.y >= block.floor) {
    land(game, block);
  }
}

export function updateFallingBlocks(game) {
  for (const block of game.fallingBlocks) {
    if (block.state === 'hanging' && leadHero(game).x >= block.trigger) {
      Object.assign(block, { state: 'warning', time: 0 });
      game.io.sfx(block.warn ? 'stoneCrack' : 'creak', false, { x: block.x });
    } else if (block.state === 'warning' && ++block.time >= warnTicks(block)) {
      Object.assign(block, { state: 'falling', time: 0 });
    } else if (block.state === 'falling') {
      fall(game, block);
    }
  }
}

// how far through its warning a block is, 0 to 1
export const blockWarning = (block) =>
  block.state === 'warning' ? block.time / warnTicks(block) : 0;
