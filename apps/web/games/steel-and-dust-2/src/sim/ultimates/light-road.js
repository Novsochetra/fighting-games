import { THOUSAND_CUTS } from '../../data/ultimates/thousand-cuts.js';
import { playUltStrike } from '../combat/hit-sound.js';
import { shake } from '../fx/camera-fx.js';
import { footingAt } from '../stage/terrain.js';
import { addBurst } from '../summons/bursts.js';
import { strikeTarget } from '../summons/strike.js';
import { ultTargets } from './common.js';

const { landAt, lightStart, lightStep, lightEvery, lightSprings, burst: BURST } = THOUSAND_CUTS;
const LOWER_EACH = 0.07;

export function startLightRoad(game, player) {
  player.y = player.leap.toY;
  player.x = player.leap.toX;
  player.light = { struck: new Set() };

  game.flashTime = 4;
  game.slowMotion = Math.max(game.slowMotion, 24);
  shake(game, 6, 24);

  playUltStrike(game, BURST, player.x);
  game.io.sfx('boom');
  game.io.sfx('ultEnd');
}

function springUp(game, player, index) {
  for (const side of [-1, 1]) {
    const x = player.x + side * (lightStart + index * lightStep);
    addBurst(game, {
      sprite: 'angkorBeam',
      x,
      y: footingAt(game.terrain, x),
      direction: side,
      scale: 1 - index * LOWER_EACH,
      behind: true,
    });
  }
}

function strikeReached(game, player, front) {
  const { struck } = player.light;
  for (const target of ultTargets(game)) {
    if (struck.has(target) || Math.abs(target.x - player.x) > front) {
      continue;
    }

    struck.add(target);
    const direction = Math.sign(target.x - player.x) || player.facing;
    strikeTarget(game, { x: player.x, direction, side: 'player' }, { target, move: BURST });
  }
}

export function runLightRoad(game, player, time) {
  const since = time - landAt;
  const index = since / lightEvery;
  if (Number.isInteger(index) && index < lightSprings) {
    springUp(game, player, index);
  }

  strikeReached(game, player, lightStart + index * lightStep);
}
