import { clamp } from '../../lib/math.js';
import { heroNear } from '../coop/heroes.js';
import { bodyPoint } from '../fighters/body-point.js';
import { STEP_UP, floorBelow } from '../stage/terrain.js';

const GRAVITY = 0.2;
const LIFT = 2.6;
// what is lobbed up at a hero on a wall top still clears him by this much
const OVER = 10;
const WAIST = 12;
const SPEED = { min: 0.8, max: 5 };

export function lobAt(drop) {
  const lift = Math.max(LIFT, Math.sqrt(2 * GRAVITY * Math.max(0, OVER - drop)));

  return { lift, flight: (lift + Math.sqrt(lift * lift + 2 * GRAVITY * drop)) / GRAVITY };
}

export function lob(game, raider, { kind, release, damage }) {
  const { x, y } = bodyPoint(raider, release);
  const hero = heroNear(game, raider.x);
  const { lift, flight } = lobAt(hero.y - WAIST - y);

  game.projectiles.push({
    kind,
    x,
    y,
    vy: -lift,
    direction: raider.facing,
    speed: clamp(((hero.x - x) * raider.facing) / flight, SPEED.min, SPEED.max),
    floor: floorBelow(game.terrain, x, y),
    side: raider.side,
    size: 0.4,
    time: 0,
    damage,
    hitTargets: new Set(),
  });
}

// on the floor it came down on; one that flew into a bank bursts on its face, not up on its top
const burstsAt = ({ y, vy, floor }) => (y - floor > Math.max(vy, STEP_UP) ? y : Math.min(y, floor));

export function flyLob(game, shot, burst) {
  shot.y += shot.vy;
  shot.vy += GRAVITY;
  shot.floor = floorBelow(game.terrain, shot.x, Math.min(shot.y, shot.floor));

  if (shot.y >= shot.floor || shot.hitTargets.size > 0) {
    shot.dead = true;
    burst(game, { x: shot.x, y: burstsAt(shot) });
  }
}
