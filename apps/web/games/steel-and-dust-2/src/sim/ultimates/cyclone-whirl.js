import { BLUE_CYCLONE } from '../../data/ultimates/blue-cyclone.js';
import { arenaBounds } from '../fighters/arena-bounds.js';
import { clamp } from '../../lib/math.js';
import { shake } from '../fx/camera-fx.js';
import { addBurst } from '../summons/bursts.js';
import { hitEveryTarget, ultTargets } from './common.js';
import { CYCLONE_AT } from './cyclone-timing.js';
import { keepThemUp, roadUnder } from './keep-up.js';

const { orbit, whirl, cycloneEvery } = BLUE_CYCLONE;
// the strip grows for its first frames, then these turn for as long as he whirls the chain
const TURNING = [5, 8];
// the share of the way to its place in the ring a raider is drawn each tick
const PULL = 0.16;

export function raiseCyclone(game, player) {
  addBurst(game, {
    sprite: 'bluetigerCyclone',
    x: player.x,
    y: player.y,
    behind: true,
    follow: { fighter: player, at: {}, loop: TURNING, whileStrip: 'nunchaku_storm' },
  });
  game.io.sfx('warp');
}

function carry(game, player, { target, angle, height }) {
  const { min, max } = arenaBounds(game, target);
  const x = player.x + Math.cos(angle) * orbit.reach;
  const y = roadUnder(game, player) - height;
  target.x = clamp(target.x + (x - target.x) * PULL, min, max);
  target.y += (y - target.y) * PULL;
}

// everyone in the air goes round him, each at a height and a place in the ring of its own; a boss
// keeps his feet on the road
function carryRound(game, player, since) {
  const flying = ultTargets(game).filter(({ state }) => state === 'juggle');
  flying.forEach((target, index) => {
    const share = index / flying.length;
    const angle = (since / orbit.ticks + share) * Math.PI * 2;
    const height = orbit.low + (orbit.high - orbit.low) * share;
    carry(game, player, { target, angle, height });
  });
}

export function whirlRound(game, player, time) {
  const since = time - CYCLONE_AT;
  keepThemUp(game);
  if (since % cycloneEvery === 0) {
    hitEveryTarget(game, player, whirl);
    shake(game, 2, 8);
    game.io.sfx('heavyBluetigerRelease', false, { x: player.x });
  }

  carryRound(game, player, since);
}
