import { AP_COLORS } from '../../art/ap-colors.js';
import { AP_HEIGHT, AP_LIGHTS } from '../../data/ap.js';
import { activeEnd } from '../../data/moves/define-move.js';
import { clamp } from '../../lib/math.js';
import { overlaps, swingBox } from '../combat/boxes.js';
import { heroesOf } from '../coop/heroes.js';
import { startMove } from '../fighters/actions.js';
import { shake } from '../fx/camera-fx.js';
import { addSparks } from '../fx/particles.js';
import { SHOT_RULES } from '../hazards/shot-rules.js';
import { floorBelow } from '../stage/terrain.js';
import { callOut } from './ap-caption.js';
import { flyAt, holdStill, steerTo } from './ap-flight.js';
import { overGround } from './ap-path.js';
import { preyOf } from './ap-prey.js';
import { cutRibbon } from './ap-ribbon.js';
import { loose } from './ap-shot.js';
import { appearFacing, facePrey } from './ap-turning.js';

const TRUE_SEAT = 0;

export const isAmongLights = (boss) => boss.move?.beats === 'falseLights' && Boolean(boss.ai.ring);

const heartOf = (game, prey) => ({
  x: prey.x,
  y: floorBelow(game.terrain, prey.x, prey.y) - AP_LIGHTS.over,
});

// where a light of the ring is: they go round the hero as one, a fifth of the way apart. The foot of the ring is
// drawn in over the stone, as one of them is her, and her head must be clear of it when she is struck out of it
function seatAt({ terrain }, ring, seat) {
  const angle = ring.turn + (seat * Math.PI * 2) / AP_LIGHTS.count;
  const x = ring.x + Math.cos(angle) * AP_LIGHTS.wide;
  const lowest = overGround(terrain, x, AP_HEIGHT.caught);
  const down = Math.sin(angle);
  const tall = down > 0 ? clamp(lowest - ring.y, 0, AP_LIGHTS.tall) : AP_LIGHTS.tall;

  return { x, y: Math.min(ring.y + down * tall, lowest) };
}

const sitDown = (game, boss) => Object.assign(boss, seatAt(game, boss.ai.ring, TRUE_SEAT));

function scatterLights(game, boss) {
  const { ai } = boss;
  ai.ring = { ...heartOf(game, preyOf(game, boss)), turn: Math.random() * Math.PI * 2 };
  holdStill(boss);
  cutRibbon(boss);
  sitDown(game, boss);

  for (let seat = 1; seat < AP_LIGHTS.count; seat++) {
    loose(game, boss, {
      kind: 'apFalseLight',
      ...seatAt(game, ai.ring, seat),
      seat,
      owner: boss,
      damage: AP_LIGHTS.damage,
      // the nearest seats go first, so she is alone at the last
      flaresAt: AP_LIGHTS.firstDart + (seat - 1) * AP_LIGHTS.dartEvery,
      flownFor: 0,
    });
  }
}

function turnRing(game, boss) {
  const { ring } = boss.ai;
  const heart = heartOf(game, preyOf(game, boss));
  const most = AP_LIGHTS.follows;
  ring.x += clamp((heart.x - ring.x) * 0.03, -most, most);
  ring.y += clamp((heart.y - ring.y) * 0.05, -most, most);
  ring.turn += AP_LIGHTS.turn;
  sitDown(game, boss);
}

const lightBox = ({ x, y }) => ({
  x: x - AP_LIGHTS.half,
  y: y - AP_LIGHTS.half,
  width: AP_LIGHTS.half * 2,
  height: AP_LIGHTS.half + AP_LIGHTS.hangs,
});

function isStruck(game, light) {
  const box = lightBox(light);
  const swung = heroesOf(game).some(
    (hero) => hero.state === 'attack' && hero.hitboxActive && overlaps(swingBox(hero), box),
  );

  return (
    swung ||
    game.projectiles.some(
      (shot) => shot.side === 'player' && overlaps(SHOT_RULES[shot.kind].area(shot), box),
    )
  );
}

const isUltimate = (game) => heroesOf(game).some((hero) => hero.state === 'ult');

function fallOut(game, boss) {
  addSparks(game, { x: boss.x, y: boss.y, count: 18, color: AP_COLORS.pale, speed: 3 });
  shake(game, 3, 12);
  game.io.sfx('apFound', false, { x: boss.x });
  startMove(game, boss, 'apFound');
  appearFacing(game, boss);
}

export function playFalseLights(game, boss, move, time) {
  if (time === 0) {
    boss.ai.ring = null;
    callOut(game, boss, move);
    flyAt(boss, AP_HEIGHT.lights);
  }

  if (time < move.startup) {
    steerTo(boss, facePrey(game, boss).x - boss.facing * AP_LIGHTS.wide, { most: 1.6 });
  } else if (time === move.startup) {
    scatterLights(game, boss);
  } else if (time < activeEnd(move)) {
    turnRing(game, boss);
    if (isStruck(game, boss) || isUltimate(game)) {
      fallOut(game, boss);
    }
  } else {
    boss.ai.ring = null;
    flyAt(boss, AP_HEIGHT.lights);
  }
}

function goDark(game, light) {
  light.dead = true;
  addSparks(game, { x: light.x, y: light.y, count: 8, color: AP_COLORS.jade, speed: 2 });
}

// it flares where it is, its way marked, then flies straight at where the hero stood
function dart(game, light) {
  const since = light.time - light.flaresAt;
  if (since === AP_LIGHTS.flare - 12) {
    const prey = preyOf(game, light.owner);
    const [dx, dy] = [prey.x - light.x, prey.y - 16 - light.y];
    const far = Math.hypot(dx, dy) || 1;
    light.way = { x: dx / far, y: dy / far };
  }

  if (since === AP_LIGHTS.flare) {
    game.io.sfx('apWisp', false, { vol: 0.7, x: light.x });
  }

  if (since >= AP_LIGHTS.flare) {
    light.x += light.way.x * AP_LIGHTS.dart;
    light.y += light.way.y * AP_LIGHTS.dart;
    light.dead = ++light.flownFor > AP_LIGHTS.dartFor;
  }
}

export function circleLight(game, light) {
  const { owner } = light;
  if (!isAmongLights(owner) || isStruck(game, light)) {
    game.io.sfx('apPop', false, { x: light.x });
    goDark(game, light);
    return;
  }

  if (!light.way) {
    Object.assign(light, seatAt(game, owner.ai.ring, light.seat));
  }

  if (light.time >= light.flaresAt) {
    dart(game, light);
  }
}
