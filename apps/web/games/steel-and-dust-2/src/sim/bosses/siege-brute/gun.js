import { BURST, MUZZLE } from '../../../data/enemies/siege-brute-beats.js';
import { heroNear } from '../../coop/heroes.js';
import { shake } from '../../fx/camera-fx.js';
import { fireBullet } from '../../hazards/siege-brute-bullet.js';
import { groundAt } from '../../stage/terrain.js';
import { passes } from './duel.js';
import { showFx } from './dust.js';
import { faceHero, standOnFloor } from './place.js';
import { atRest } from './stand.js';

const LETS_GO = 16;
const KICKS = 4;
const LOWERS = 14;

const muzzleOf = ({ x, y, facing }) => ({ x: x + facing * MUZZLE.ahead, y: y - MUZZLE.up });

// his bullets fly over the higher of the two floors, his or the hero's
function laneOf(game, boss) {
  const floor = Math.min(boss.y, groundAt(game.terrain, heroNear(game, boss.x).x));

  return floor - BURST.lane;
}

function fire(game, boss, act) {
  const from = muzzleOf(boss);
  fireBullet(game, { from, direction: boss.facing, lane: act.lane });
  showFx(game, { sprite: 'siegeFlash', ...from, direction: -boss.facing });
  shake(game, 2, 6);
  game.io.sfx('siegeShoots', false, { x: from.x });
}

const shotsOf = ({ bursts }) =>
  bursts.flatMap((burst) =>
    Array.from({ length: BURST.shots }, (_, i) => burst + i * BURST.between),
  );

function poseOf(duel, { age, beats }, shots) {
  if (age < beats.turns || age > shots[shots.length - 1] + LOWERS) {
    return atRest(duel);
  }

  return shots.some((shot) => age >= shot && age < shot + KICKS) ? ['gun', 1] : ['gun', 0];
}

export function playGun(game, boss, act) {
  const { duel } = boss;
  const { turns, bursts } = act.beats;
  standOnFloor(game, boss);
  if (bursts.every((burst) => act.age < burst - LETS_GO || act.age > burst + LETS_GO)) {
    faceHero(game, boss);
    act.lane = laneOf(game, boss);
  }

  if (passes(act, turns) || bursts.slice(1).some((burst) => passes(act, burst - LETS_GO))) {
    game.io.sfx('siegeSpins', false, { x: boss.x });
  }

  const shots = shotsOf(act.beats);
  duel.pose = poseOf(duel, act, shots);
  duel.shivers = duel.pose[1] && duel.pose[0] === 'gun' ? 1 : 0;
  if (shots.some((shot) => passes(act, shot))) {
    fire(game, boss, act);
  }
}
