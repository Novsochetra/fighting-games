import { shake } from '../fx/camera-fx.js';
import { addDust } from '../fx/particles.js';
import { updateEffects } from '../fx/update-effects.js';
import { isHero, heroesOf, leadHero } from '../coop/heroes.js';
import { land } from '../fighters/landing.js';
import { placeOnGround } from '../fighters/terrain-motion.js';
import { refreshPose } from '../pose/refresh-pose.js';
import { attachScarf, updateScarf } from '../pose/scarf.js';
import { waterAt } from '../../data/missions/moats.js';
import { floorBelow, groundAt } from './terrain.js';

const FALL_SPEED = 4;

// a lift may set its heroes down over open air, on the deck that waits there (a pedestal left
// hanging at a terrace's broken edge); anywhere else on the ground
export function floorAt(terrain, x) {
  return waterAt(terrain, x) ? floorBelow(terrain, x, -Infinity) : groundAt(terrain, x);
}

// every hero goes over to the next zone at once, where they stood on the screen: the ride is only
// a picture of the way between, so nothing can strike them and no one is left behind
function carryOver(game, hero, shift) {
  if (hero.away) {
    return;
  }

  Object.assign(hero, { x: hero.x + shift, vx: 0, vy: 0, airborne: false, state: 'idle' });
  Object.assign(hero, { move: null, stateTime: 0 });
  placeOnGround(game.terrain, hero);
  hero.y = waterAt(game.terrain, hero.x) ? floorAt(game.terrain, hero.x) : hero.y;
  attachScarf(hero);
  refreshPose(hero);
}

// the ride as the stage keeps it: the exit's own settings, and the camera and floor it leaves
// and arrives at
function rideOf(game, exit) {
  const middle = exit.x + exit.width / 2;
  const ends = (cameraX, screenX, x) => ({ cameraX, screenX, floor: floorAt(game.terrain, x) });

  return {
    phase: 'ride',
    kind: exit.kind,
    art: exit.art,
    opening: exit.opening,
    time: 0,
    length: exit.ride,
    brace: exit.brace,
    ease: exit.ease,
    midFloor: exit.midFloor,
    kit: exit.kit,
    carrier: { x: exit.x + exit.shift, width: exit.width },
    from: ends(exit.fromCameraX, exit.fromScreenX, middle),
    to: ends(exit.toCameraX, exit.toScreenX, middle + exit.shift),
  };
}

// the raiders the zone left lying, and what was still in the air, stay behind with it
export function startRide(game, exit) {
  game.fighters = game.fighters.filter((fighter) => isHero(game, fighter));
  Object.assign(game, { projectiles: [], shockwaves: [] });

  heroesOf(game).forEach((hero) => carryOver(game, hero, exit.shift));
  game.stage.exit = rideOf(game, exit);

  // the rest of this tick holds the heroes to what the camera shows, now the zone ahead
  game.arena = null;
  game.stage.roadFrom = exit.toCameraX;
  game.camera.x = exit.toCameraX;

  shake(game, 1, exit.brace);
  game.io.sfx(exit.kind === 'fall' ? 'crumble' : 'creak');
}

function drop(game) {
  for (const hero of heroesOf(game)) {
    Object.assign(hero, { state: 'air', airborne: true, vy: FALL_SPEED });
  }

  game.io.sfx('break');
}

function arrive(game, ride) {
  const { stage } = game;
  Object.assign(stage, { exit: null, zoneIndex: stage.zoneIndex + 1, roadFrom: ride.to.cameraX });
  stage.landed = leadHero(game).x;
  game.arena = null;

  for (const hero of heroesOf(game)) {
    if (hero.airborne) {
      Object.assign(hero, { airborne: false, vy: 0 });
      land(game, hero, hero.y);
    }
  }

  const { x, width } = ride.carrier;
  addDust(game, { x: x + width / 2, y: ride.to.floor, count: ride.kind === 'fall' ? 14 : 6 });
  shake(game, ride.kind === 'fall' ? 3 : 1, 10);
  game.io.sfx('heavy');
}

export function stepRide(game) {
  const ride = game.stage.exit;
  ride.time++;

  for (const hero of heroesOf(game).filter((each) => !each.away)) {
    hero.animTime++;
    refreshPose(hero);
    updateScarf(hero, game.tickCount);
  }

  if (ride.kind === 'fall' && ride.time === ride.brace) {
    drop(game);
  }

  if (ride.time >= ride.length) {
    arrive(game, ride);
  }

  updateEffects(game);
}
