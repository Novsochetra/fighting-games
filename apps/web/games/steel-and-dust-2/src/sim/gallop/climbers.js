import { ENEMY_TYPES } from '../../data/enemies/enemy-types.js';
import { CLIMB, HAUL } from '../../data/gallop-fight.js';
import { shake } from '../fx/camera-fx.js';
import { addBurst } from '../summons/bursts.js';
import { spawnOntoDeck } from './boarders.js';
import { seatInTree } from './perched.js';
import { pressDown } from './weight.js';

// a diver due on the raft comes up out of the lake in front of it instead of in a boat, his bubbles
// going before him, and two of the last wave sit waiting in a tree (perched.js)
export function sendAboard(game, kind) {
  const { gallop, stage } = game;
  if (!gallop || stage.zoneIndex !== gallop.index) {
    return false;
  }

  if (seatInTree(game, kind)) {
    return true;
  }

  if (!ENEMY_TYPES[kind].dives) {
    return false;
  }

  const along = CLIMB.along[gallop.climbers.length % CLIMB.along.length];
  gallop.climbers.push({ kind, along, time: 0 });

  return true;
}

// how he is seen as he hauls himself up: the frame, and how far his hands are over the deck's edge
export function haulAt(time) {
  const since = time - CLIMB.bubbles;
  const i = since < 0 ? -1 : HAUL.findIndex(({ to }) => since < to);
  if (i < 0) {
    return null;
  }

  const { to, frame, up } = HAUL[i];
  const from = HAUL[i - 1]?.to ?? 0;
  const share = (since - from) / (to - from);

  return { frame, up: Math.round(up[0] + (up[1] - up[0]) * (1 - (1 - share) ** 2)) };
}

const TAKES_HOLD = CLIMB.bubbles + HAUL[1].to;

function splashUp(game, x) {
  addBurst(game, { sprite: 'jadeSplash', x, y: 200, scale: 1 });
  game.io.sfx('splash', false, { x });
  shake(game, 1, 8);

  return game.summons[game.summons.length - 1];
}

function hopAboard(game, raft, { kind, along }) {
  const raider = spawnOntoDeck(game, kind, { x: raft.x + along, y: raft.y, vy: CLIMB.hop });
  game.gallop.wet.push({ fighter: raider, time: -1 });
}

function climbOn(game, raft, climber) {
  const x = raft.x + climber.along;
  climber.time += 1;
  if (climber.time === CLIMB.bubbles) {
    climber.splash = splashUp(game, x);
  } else if (climber.splash) {
    climber.splash.x = x;
  }

  if (climber.time === TAKES_HOLD) {
    pressDown(game.gallop, x);
  } else if (climber.time === CLIMB.bubbles + CLIMB.hauls) {
    hopAboard(game, raft, climber);
  }
}

export function updateClimbers(game, gallop, raft) {
  gallop.climbers.forEach((climber) => climbOn(game, raft, climber));
  gallop.climbers = gallop.climbers.filter(({ time }) => time < CLIMB.bubbles + CLIMB.hauls);
  gallop.wet.forEach((one) => {
    one.time += 1;
  });
  gallop.wet = gallop.wet.filter(({ time }) => time < CLIMB.wet);
}

export const yetToBoard = ({ gallop }) =>
  gallop ? gallop.climbers.length + gallop.perched.length : 0;
