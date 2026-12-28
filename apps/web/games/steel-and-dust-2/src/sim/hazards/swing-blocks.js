import { VIEW_WIDTH } from '../../config.js';
import { SWING_BLOCK, SWING_BLOW } from '../../data/swing-blocks.js';
import { applyHit } from '../combat/apply-hit.js';
import { hurtBox, overlaps } from '../combat/boxes.js';
import { addDust } from '../fx/particles.js';
import { hazardAttacker } from './hazard-attacker.js';
import { SWING_BEAT, stoneSpot, swingPhase, swingSpeed } from './swing-block-beat.js';

export function createSwingBlocks(blocks) {
  return blocks.map((block) => ({ ...block, time: 0, struck: [], way: 0 }));
}

function stoneArea(block) {
  const { x, y } = stoneSpot(block);
  const { halfWidth, halfHeight } = SWING_BLOCK;

  return { x: x - halfWidth, y: y - halfHeight, width: halfWidth * 2, height: halfHeight * 2 };
}

// a raider it fells is the hero's hit, so it scores; the hero is hurt as by a raider's
function fell(game, target, direction) {
  const hero = target.side === 'player';
  const attacker = hazardAttacker(
    { x: target.x - direction * 12, direction, side: hero ? 'enemy' : 'player' },
    hero ? 'none' : 'axe',
  );
  const move = hero ? SWING_BLOW.hero : SWING_BLOW.raider;

  return applyHit(game, { attacker, target, move, x: target.x, y: target.y - 24 });
}

function sweep(game, block, direction) {
  if (block.way !== direction) {
    Object.assign(block, { way: direction, struck: [] });
  }

  const area = stoneArea(block);
  for (const fighter of game.fighters.slice()) {
    const body = !block.struck.includes(fighter) && !fighter.entering && hurtBox(fighter);
    if (body && overlaps(area, body) && fell(game, fighter, direction)) {
      block.struck.push(fighter);
    }
  }
}

const isSeen = (game, { x }) => x > game.camera.x && x < game.camera.x + VIEW_WIDTH;

function cue(game, block) {
  const { phase, at } = swingPhase(block.time);
  if (at !== 0 || !isSeen(game, block)) {
    return;
  }

  if (phase === 'haul') {
    game.io.sfx('creak', false, { x: block.x });
  } else if (phase === 'swing') {
    addDust(game, { ...stoneSpot(block), count: 4 });
    game.io.sfx('swingHeavy', false, { x: block.x });
  }
}

export function updateSwingBlocks(game) {
  for (const block of game.swingBlocks) {
    block.time = (block.time + 1) % SWING_BEAT;
    cue(game, block);

    const speed = swingSpeed(block.time);
    if (Math.abs(speed) >= SWING_BLOCK.fells) {
      sweep(game, block, Math.sign(speed));
    }
  }
}
