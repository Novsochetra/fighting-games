import { THOUSAND_CUTS } from '../../data/ultimates/thousand-cuts.js';
import { playUltStrike } from '../combat/hit-sound.js';
import { shake } from '../fx/camera-fx.js';
import { footingAt } from '../stage/terrain.js';
import { addBurst } from '../summons/bursts.js';
import { strikeTarget } from '../summons/strike.js';
import { ultTargets } from './common.js';

const { chopAt, waveSpeed, waveStart, waveTicks, split } = THOUSAND_CUTS;
// ticks before the chop that its sweep starts, so it is whole as the blade bites
const SWEEP_LEAD = 3;
const SWEEP_AHEAD = 12;
// from the middle of each sweep down to its foot, on the road
const SWEEP_UP = 27;
const SMALL_SWEEP_UP = 18;
const SLIVERS_EVERY = 3;

function sweepDown(game, player) {
  const { toX, toY } = player.leap;
  addBurst(game, {
    sprite: 'angkorSweep',
    x: toX + player.facing * SWEEP_AHEAD,
    y: toY - SWEEP_UP,
    direction: player.facing,
    behind: true,
  });
}

function sendSweep(game, player, { sprite, side, up }) {
  addBurst(game, {
    sprite,
    x: player.x + side * waveStart,
    y: player.y - up,
    direction: side,
    behind: true,
    flight: { speed: waveSpeed, ticks: waveTicks, up },
  });
}

function chop(game, player) {
  const { facing } = player;
  player.wave = { fromX: player.x, facing, struck: new Set() };

  sendSweep(game, player, { sprite: 'angkorSweep', side: facing, up: SWEEP_UP });
  sendSweep(game, player, { sprite: 'angkorSweepSmall', side: -facing, up: SMALL_SWEEP_UP });

  game.flashTime = 3;
  game.slowMotion = Math.max(game.slowMotion, 24);
  shake(game, 6, 24);

  playUltStrike(game, split, player.x);
  game.io.sfx('boom');
  game.io.sfx('ultEnd');
}

function leaveSlivers(game, { fromX, facing }, front) {
  const x = fromX + facing * (waveStart + front);
  addBurst(game, {
    sprite: 'angkorSlivers',
    x,
    y: footingAt(game.terrain, x) - SWEEP_UP,
    direction: facing,
    behind: true,
  });
}

function strikeReached(game, { fromX, facing, struck }, front) {
  for (const target of ultTargets(game)) {
    if (struck.has(target) || Math.abs(target.x - fromX) > front + waveStart) {
      continue;
    }

    struck.add(target);
    const direction = Math.sign(target.x - fromX) || facing;
    strikeTarget(game, { x: fromX, direction, side: 'player' }, { target, move: split });
  }
}

export function runBladeWave(game, player, time) {
  if (time === chopAt - SWEEP_LEAD) {
    sweepDown(game, player);
  }

  if (time < chopAt) {
    return;
  }

  if (time === chopAt) {
    chop(game, player);
  }

  const since = time - chopAt;
  const front = since * waveSpeed;
  if (since > 0 && since <= waveTicks && since % SLIVERS_EVERY === 0) {
    leaveSlivers(game, player.wave, front);
  }

  strikeReached(game, player.wave, front);
}
