import { overlaps } from '../combat/boxes.js';
import { shake } from '../fx/camera-fx.js';
import { addDust } from '../fx/particles.js';
import { skimGround } from './crescents.js';
import { WAVE_HEIGHT, waveArea } from './sambor-rules.js';
import { knockProp, timberPropsIn } from './timber-props.js';
import { knockAllShores, shoreBox } from './topples.js';

export const WAVE_SPEED = 3.4;
const WAVE_DAMAGE = 8;
const PIER_HALF = 10;
const PIER_STANDS = 1;
const HOLDS = new Set(['standing', 'leaning']);

export function spawnRoarWaves(game, lion) {
  for (const direction of [-1, 1]) {
    const x = lion.x + direction * lion.def.halfWidth * lion.scale;
    game.projectiles.push({
      kind: 'roarWave',
      x,
      y: lion.y,
      direction,
      side: lion.side,
      time: 0,
      damage: WAVE_DAMAGE,
      speed: WAVE_SPEED,
      hitTargets: new Set(),
    });
    addDust(game, { x, y: lion.y, count: 5 });
  }
}

const pierBox = ({ x, y }) => ({
  x: x - PIER_HALF,
  y: y - WAVE_HEIGHT,
  width: PIER_HALF * 2,
  height: WAVE_HEIGHT,
});

// a pier stands up to one roar, so the hero may bring it down himself before the next does
function shakePier(game, pier) {
  pier.roars = (pier.roars ?? 0) + 1;
  if (pier.roars > PIER_STANDS) {
    knockAllShores(game, pier);
    return;
  }

  addDust(game, { x: pier.x, y: pier.y, count: 10 });
  shake(game, 2, 12);
  game.io.sfx('creak', false, { x: pier.x });
}

function breaksOn(game, area) {
  const pier = (game.topples ?? []).find(
    (topple) =>
      HOLDS.has(topple.state) &&
      [pierBox(topple), ...topple.shores.map(shoreBox)].some((box) => overlaps(area, box)),
  );
  if (pier) {
    shakePier(game, pier);
    return true;
  }

  const [prop] = timberPropsIn(game, area);
  if (prop) {
    knockProp(game, prop);
  }

  return Boolean(prop);
}

export function runRoarWave(game, wave) {
  skimGround(game, wave);
  if (!wave.dead && breaksOn(game, waveArea(wave))) {
    wave.dead = true;
  }

  if (wave.time % 5 === 0) {
    addDust(game, { x: wave.x - wave.direction * 6, y: wave.y, count: 1 });
  }
}
