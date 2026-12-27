import { COLORS } from '../../art/colors.js';
import { VIEW_WIDTH } from '../../config.js';
import { strikePharaohSpells } from '../bosses/pharaoh-targets.js';
import { trailColorOf } from '../fighters/hero-colors.js';
import { breakCratesIn } from '../items/crates.js';
import { strikeRoad } from './road-props.js';
import { missionOf } from '../stage/mission.js';
import { groundAt } from '../stage/terrain.js';
import { FLIGHT } from './flights.js';
import { diveToward } from './shot-aim.js';
import { hintAtShot } from './shot-hint.js';
import { hitArea } from './shot-hits.js';
import { leaveTrail } from './shot-trails.js';
import { SHOT_RULES } from './shot-rules.js';
import { standInStakes, stopAtStakes } from './stuck-shots.js';
import { heroNear } from '../coop/heroes.js';

const DEFAULT_SPEED = 4.6;
const KNIFE_SPEED = 3.1;

export function spawnSlashWave(game, fighter, move) {
  game.projectiles.push({
    kind: 'wave',
    x: fighter.x + fighter.facing * 18,
    y: fighter.y - 22,
    direction: fighter.facing,
    side: fighter.side,
    time: 0,
    damage: move.waveDamage,
    speed: move.waveSpeed,
    hitTargets: new Set(),
    color: trailColorOf(game, fighter),
  });
}

export function tossKnife(game, fighter) {
  const x = fighter.x + fighter.facing * 10;
  const { knifeLook } = missionOf(game);
  game.projectiles.push({
    kind: 'knife',
    x,
    y: fighter.y - 24 * fighter.scale,
    vy: diveToward(fighter, heroNear(game, fighter.x), { x, speed: KNIFE_SPEED }),
    direction: fighter.facing,
    side: fighter.side,
    time: 0,
    damage: 6,
    speed: KNIFE_SPEED,
    hitTargets: new Set(),
    color: COLORS.steel,
    ...(knifeLook ? { look: knifeLook } : {}),
  });
  game.io.sfx('swingSpear', false, { vol: 0.6, x: fighter.x, dir: fighter.facing });
}

const OWN_FLOOR = new Set(['fire', 'bamboo', ...Object.keys(FLIGHT)]);

// a thrown or fired shot breaks on a rise in the road
export function hitsGround(terrain, shot) {
  return !OWN_FLOOR.has(shot.kind) && shot.y >= groundAt(terrain, shot.x);
}

function moveShot(game, shot) {
  shot.x += shot.direction * (shot.speed ?? DEFAULT_SPEED);
  shot.time++;
  if (FLIGHT[shot.kind]) {
    FLIGHT[shot.kind](game, shot);
  } else if (shot.vy) {
    shot.y += shot.vy;
  }

  if (hitsGround(game.terrain, shot)) {
    shot.dead = true;
  }

  const rules = SHOT_RULES[shot.kind];
  if (rules.rehitEvery && shot.time % rules.rehitEvery === 0) {
    shot.hitTargets.clear();
  }
}

function stillFlying(game, shot) {
  const cameraX = game.camera.x;

  return (
    !shot.dead &&
    shot.time < SHOT_RULES[shot.kind].range &&
    shot.x > cameraX - 40 &&
    shot.x < cameraX + VIEW_WIDTH + 40
  );
}

const isFired = ({ kind, side }) => (kind === 'knife' || kind === 'bolt') && side === 'enemy';

function flyOn(game, shot) {
  moveShot(game, shot);
  leaveTrail(game, shot);
  const rules = SHOT_RULES[shot.kind];
  const area = rules.area(shot);
  if (isFired(shot)) {
    hintAtShot(game, shot);
  }

  if (isFired(shot) && stopAtStakes(game, shot, area)) {
    return;
  }

  if (rules.hit && (!rules.armed || rules.armed(shot))) {
    hitArea(game, { shot, area, hit: rules.hit });
  }

  if (shot.side === 'player') {
    breakCratesIn(game, area);
    strikeRoad(game, area, shot.direction);
    strikePharaohSpells(game, shot, area);
  }
}

export function updateProjectiles(game) {
  for (const shot of game.projectiles.slice()) {
    if (shot.stuckIn) {
      standInStakes(shot);
    } else {
      flyOn(game, shot);
    }
  }

  game.projectiles = game.projectiles.filter((shot) => stillFlying(game, shot));
}
