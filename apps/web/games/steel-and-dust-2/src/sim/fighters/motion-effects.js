import { WEAPONS } from '../../data/weapons/index.js';
import { randomBetween } from '../../lib/math.js';
import { enemySpriteFrame } from '../enemy-animation.js';
import { heelDust } from '../fx/landing-dust.js';
import { wadeStep } from '../hazards/wading.js';
import { RUN_STRIDE_TICKS, heroAnimation } from '../hero-animation.js';
import { hasFightTrail, updateFightTrail } from './fight-trail.js';
import { isPlayer } from './loadout.js';
import { floorUnder } from './terrain-motion.js';

const RUN_WIND_TICKS = 6;

// a few spaced echoes, not one per tick
function wantsAfterimage(fighter) {
  if (fighter.state === 'dash') {
    return fighter.dashFrame === null && fighter.stateTime % 4 === 1 && fighter.stateTime < 14;
  }

  const move = fighter.move;

  return (
    fighter.state === 'attack' &&
    move &&
    move.afterimages &&
    fighter.hitboxActive &&
    fighter.animTime % 3 === 0
  );
}

// a hero with a trail of his own leaves no echo, but his frame is asked for all the same: that
// starts his strip, which times his strides
function addAfterimage(game, fighter) {
  const sprite = isPlayer(fighter) ? heroAnimation(fighter) : enemySpriteFrame(fighter);
  if (hasFightTrail(game, fighter)) {
    return;
  }

  fighter.afterimages.push({
    x: fighter.x,
    y: fighter.y,
    joints: fighter.joints,
    facing: fighter.facing,
    pose: fighter.pose,
    sprite,
    row: isPlayer(fighter) ? WEAPONS[fighter.weapon.id].spriteRow : 0,
    life: 12,
    ghost: fighter.move?.ghost,
  });
}

function addWindLine(game, fighter) {
  game.particles.push({
    kind: 'streak',
    x: fighter.x - fighter.facing * randomBetween(4, 10),
    y: fighter.y - randomBetween(6, 30),
    vx: -fighter.facing * randomBetween(1.2, 2.2),
    vy: 0,
    life: 10,
    maxLife: 10,
    length: randomBetween(5, 10) | 0,
  });
}

// only a run throws up a road's own strip of dust (fx/landing-dust.js), and only as it sets off (`ran`)
function footfall(game, fighter, { back, count, ran = Infinity }) {
  if (fighter.wading) {
    wadeStep(game, fighter);
    return;
  }

  const y = floorUnder(game.terrain, fighter);
  heelDust(game, { x: fighter.x, y, way: fighter.facing, count, ran, back });
}

// a run kicks dust up and sounds a footstep with each stride, and streams the air past the hero
function addRunEffects(game, fighter) {
  const strideTime = fighter.animTime - fighter.spriteStart;
  if (strideTime % RUN_STRIDE_TICKS === 0) {
    footfall(game, fighter, { back: 6, count: 2, ran: strideTime });
    if (!fighter.wading) {
      game.io.sfx('step', false, { x: fighter.x });
    }
  }

  if (fighter.animTime % RUN_WIND_TICKS === 0) {
    addWindLine(game, fighter);
  }
}

const isTreading = (fighter) =>
  fighter.state === 'walk' && !fighter.entering && !fighter.def?.floats;

export function addMotionEffects(game, fighter) {
  if (wantsAfterimage(fighter)) {
    addAfterimage(game, fighter);
  }

  updateFightTrail(game, fighter);

  if (fighter.state === 'dash' && fighter.stateTime < 12 && fighter.stateTime % 2 === 0) {
    addWindLine(game, fighter);
  }

  if (isTreading(fighter) && fighter.animTime % 14 === 0) {
    footfall(game, fighter, { back: 5, count: 1 });
  }

  if (fighter.state === 'run') {
    addRunEffects(game, fighter);
  }

  for (const image of fighter.afterimages) {
    image.life--;
  }

  fighter.afterimages = fighter.afterimages.filter((image) => image.life > 0);
}
