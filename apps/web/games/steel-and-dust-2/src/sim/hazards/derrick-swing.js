import { VIEW_WIDTH } from '../../config.js';
import { DERRICK } from '../../data/derricks.js';
import { HAMMER_SLAM } from '../../data/hammers.js';
import { smoothstep } from '../../lib/math.js';
import { applyHit } from '../combat/apply-hit.js';
import { hurtBox, overlaps } from '../combat/boxes.js';
import { shake } from '../fx/camera-fx.js';
import { addDust } from '../fx/particles.js';
import { isFightOver } from '../stage/loot-time.js';
import { floorBelow } from '../stage/terrain.js';
import { firstLift, letDown, raisedBy, windUp } from './derrick-lift.js';
import { hazardAttacker } from './hazard-attacker.js';

const HEARD = VIEW_WIDTH / 2 + 60;

export const createDerricks = (derricks = []) =>
  derricks.map((derrick) => ({
    ...derrick,
    state: 'still',
    time: 0,
    swing: 0,
    lift: firstLift(derrick),
    struck: [],
    spared: [],
  }));

const phaseOf = ({ beat, time }) => (time / beat) * Math.PI * 2;

export function blockAt(derrick) {
  const { x, y, reach, beat, side, swing, state } = derrick;
  const length = derrick.length - raisedBy(derrick);
  const isMoving = state === 'swinging' || state === 'settling';
  const phase = isMoving ? phaseOf(derrick) : 0;
  const offset = side * reach * swing * Math.sin(phase);
  const speed = (side * reach * swing * Math.cos(phase) * Math.PI * 2) / beat;

  return { x: x + offset, y: y + Math.sqrt(length * length - offset * offset), offset, speed };
}

export function blockBox({ x, y }) {
  const { halfWidth, height } = DERRICK;

  return { x: x - halfWidth, y: y - height, width: halfWidth * 2, height };
}

// whoever the block meets is thrown on the way it goes; a raider is the hero's hit, as under the
// foundry's hammers, so it scores
function strike(game, block, target) {
  const hero = target.side === 'player';
  const direction = Math.sign(block.speed);
  const attacker = hazardAttacker(
    { x: target.x - direction, direction, side: hero ? 'enemy' : 'player' },
    hero ? 'none' : 'axe',
  );
  const move = hero ? HAMMER_SLAM.hero : HAMMER_SLAM.raider;

  if (applyHit(game, { attacker, target, move, x: target.x, y: target.y - 18 })) {
    shake(game, 3, 10);
  }
}

export const fastest = ({ reach, beat }) => (reach * Math.PI * 2) / beat;

export const isSlow = (derrick, { speed }) => Math.abs(speed) < DERRICK.harmless * fastest(derrick);

const isBefore = (block, target) => (target.x - block.x) * Math.sign(block.speed) > -DERRICK.behind;

function underBlock(game, block) {
  const area = blockBox(block);

  return game.fighters.filter((target) => {
    const body = target.entering ? null : hurtBox(target);

    return Boolean(body) && overlaps(area, body);
  });
}

// once a pass, and only whoever it comes at. At the ends of its swing it hangs for a moment: one under
// it then is spared till he is clear of it, so it goes from him as harmlessly as it came
function meet(game, derrick, block) {
  const under = underBlock(game, block);
  if (isSlow(derrick, block)) {
    Object.assign(derrick, { struck: [], spared: under });
    return;
  }

  derrick.spared = derrick.spared.filter((target) => under.includes(target));
  const passed = [...derrick.struck, ...derrick.spared];
  for (const target of under.filter((each) => !passed.includes(each) && isBefore(block, each))) {
    derrick.struck.push(target);
    strike(game, block, target);
  }
}

function sound(game, key, x) {
  if (Math.abs(x - game.camera.x - VIEW_WIDTH / 2) < HEARD) {
    game.io.sfx(key, false, { x });
  }
}

function brushFloor(game, { x, y }) {
  const floor = floorBelow(game.terrain, x, y);
  if (floor - y <= DERRICK.brush) {
    addDust(game, { x, y: floor, count: 3 });
  }
}

function cue(game, derrick, { before, now }) {
  if (before.speed * now.speed < 0) {
    sound(game, 'blockCreak', now.x);
  }

  if (before.offset * now.offset < 0) {
    sound(game, 'blockWhoosh', now.x);
    brushFloor(game, now);
  }
}

const waveHasCome = ({ stage, arena }, { zone, wave }) =>
  stage.zoneIndex === zone && Boolean(arena) && stage.waveIndex >= wave;

const fightIsOver = (game, { zone, last = Infinity }) =>
  game.stage.zoneIndex !== zone ||
  game.stage.waveIndex > last ||
  Boolean(game.stage.exit) ||
  isFightOver(game);

function swingOn(game, derrick) {
  const before = blockAt(derrick);
  derrick.time++;
  if (derrick.state === 'settling') {
    derrick.swing = Math.max(0, derrick.swing - 1 / (derrick.beat * DERRICK.settle));
    windUp(derrick);
  } else {
    derrick.swing = smoothstep(derrick.time / (derrick.beat * DERRICK.build));
  }

  const now = blockAt(derrick);
  cue(game, derrick, { before, now });
  meet(game, derrick, now);
}

const ADVANCE = {
  still(game, derrick) {
    if (waveHasCome(game, derrick)) {
      Object.assign(derrick, { state: 'loosed', time: 0 });
      sound(game, 'blockCreak', derrick.x);
    }
  },

  loosed(game, derrick) {
    derrick.time++;
    letDown(derrick);
    if (derrick.time >= DERRICK.loosed) {
      Object.assign(derrick, { state: 'swinging', time: 0 });
    }
  },

  swinging(game, derrick) {
    swingOn(game, derrick);
    if (fightIsOver(game, derrick)) {
      derrick.state = 'settling';
    }
  },

  settling(game, derrick) {
    swingOn(game, derrick);
    if (derrick.swing === 0) {
      Object.assign(derrick, { state: 'hung', time: 0 });
    }
  },

  hung(game, derrick) {
    derrick.time++;
    windUp(derrick);
  },
};

export function updateDerricks(game) {
  for (const derrick of game.derricks) {
    ADVANCE[derrick.state]?.(game, derrick);
  }
}
