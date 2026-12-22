import { FX_COLORS } from '../../art/fx-colors.js';
import { applyHit } from '../combat/apply-hit.js';
import { hurtBox, overlaps } from '../combat/boxes.js';
import { heroNear } from '../coop/heroes.js';
import { onScreen } from '../fighters/arena-bounds.js';
import { bodyPoint } from '../fighters/body-point.js';
import { shake } from '../fx/camera-fx.js';
import { addDust } from '../fx/particles.js';
import { missionOf } from '../stage/mission.js';
import { floorBelow } from '../stage/terrain.js';
import { hazardAttacker } from './hazard-attacker.js';

export const STEP_BLOCK = { size: 32, flight: 58, high: 50, stands: 900, cracks: 90, most: 2 };
// it leaves his hand as his arm comes over
const HAND = { ahead: -6, up: 40 };
const EDGE = 26;
// a deck or a stone no higher than this is what it lands on
const OVERHEAD = 40;
const BLOCK_HIT = {
  damage: 16,
  knockback: [2.6, -3.4],
  knockdown: true,
  hitstop: 9,
  hitstun: 26,
};

export function lobStepBlock(game, boss) {
  const from = bodyPoint(boss, HAND);
  const x = Math.round(onScreen(game, heroNear(game, boss.x).x, EDGE));
  const floor = Math.min(boss.y, floorBelow(game.terrain, x, boss.y - OVERHEAD));
  game.stepBlocks.push({
    ...from,
    from,
    to: { x, y: floor },
    side: boss.side,
    state: 'flies',
    time: 0,
  });
  game.io.sfx('swingAxeBig', false, { x: boss.x });
}

function flownTo({ from, to }, share) {
  const over = 4 * STEP_BLOCK.high * share * (1 - share);

  return { x: from.x + (to.x - from.x) * share, y: from.y + (to.y - from.y) * share - over };
}

function crush(game, block) {
  const { size } = STEP_BLOCK;
  const area = { x: block.x - size / 2 - 4, y: block.y - size, width: size + 8, height: size };
  for (const target of game.fighters.filter((each) => each.side !== block.side)) {
    const body = hurtBox(target);
    if (body && overlaps(area, body)) {
      const direction = target.x < block.x ? -1 : 1;
      const attacker = hazardAttacker({ x: block.x, direction, side: block.side }, 'none');
      applyHit(game, { attacker, target, move: BLOCK_HIT, x: target.x, y: target.y - 16 });
    }
  }
}

// a road shares one set of decks between its runs: this one takes its own before a block joins it
function ownPlatforms(game) {
  if (game.terrain.platforms === missionOf(game).terrain.platforms) {
    game.terrain = { ...game.terrain, platforms: [...game.terrain.platforms] };
  }

  return game.terrain.platforms;
}

function crumble(game, block) {
  const { platforms } = game.terrain;
  const at = platforms.indexOf(block.deck);
  if (at >= 0) {
    platforms.splice(at, 1);
  }

  block.state = 'gone';
  addDust(game, { x: block.x, y: block.y, count: 14, color: FX_COLORS.gravel });
  game.io.sfx('break', false, { x: block.x });
}

function land(game, block) {
  const { size, most } = STEP_BLOCK;
  crush(game, block);
  const standing = game.stepBlocks.filter(({ state }) => state === 'stands');
  if (standing.length >= most) {
    crumble(game, standing[0]);
  }

  block.deck = { x: block.x - size / 2, y: block.y - size, width: size, kind: 'fallenBlock' };
  ownPlatforms(game).push(block.deck);
  Object.assign(block, { state: 'stands', time: 0 });
  addDust(game, { x: block.x, y: block.y, count: 12, color: FX_COLORS.gravel });
  shake(game, 5, 14);
  game.io.sfx('heavy', false, { x: block.x });
}

function fly(game, block) {
  const share = Math.min(1, block.time / STEP_BLOCK.flight);
  Object.assign(block, flownTo(block, share));
  if (share >= 1) {
    land(game, block);
  }
}

function breakWaves(game, block) {
  for (const wave of game.projectiles) {
    const ahead = (block.x - wave.x) * wave.direction;
    if (wave.look === 'flood' && ahead > 0 && ahead < STEP_BLOCK.size && wave.time < wave.breakAt) {
      wave.breakAt = wave.time;
    }
  }
}

function stand(game, block) {
  breakWaves(game, block);
  if (block.time >= STEP_BLOCK.stands || game.lootTime > 0) {
    crumble(game, block);
  }
}

export function updateStepBlocks(game) {
  for (const block of game.stepBlocks) {
    block.time++;
    (block.state === 'flies' ? fly : stand)(game, block);
  }

  game.stepBlocks = game.stepBlocks.filter(({ state }) => state !== 'gone');
}

export const isCracking = ({ state, time }) =>
  state === 'stands' && time >= STEP_BLOCK.stands - STEP_BLOCK.cracks;
