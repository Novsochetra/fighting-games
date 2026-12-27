import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { VIEW_WIDTH } from '../../../src/config.js';
import {
  LYING_REACH,
  STANDING_REACH,
  USUAL_REACH,
} from '../../../src/data/enemies/raider-reach.js';
import { spawnRaiderAt } from '../../../src/sim/stage/spawn-enemy.js';
import { STEP_UP, floorBelow, isWall } from '../../../src/sim/stage/terrain.js';
import { tick } from '../../../src/sim/tick.js';
import { PREAH_KHAN, openZone, zoneOf } from '../../support/preah-khan-route.js';
import { stand } from '../../support/ride-game.js';
import { seededRandom } from '../../support/seeded-random.js';

const originalRandom = Math.random;
const EVERY = 4;
const SECOND = 60;
// what the mission lets a body or a foot stick out, and a pixel of the walk; one who stands steps in only from 3 more
// (`SLACK` in brink.js), or he would tread to and fro on the edge
const OUT = { lying: PREAH_KHAN.bodyOverhang + 1, standing: PREAH_KHAN.keepsWithin + 3 };

// a road of its own for each man: its planks fall as a hero goes by
function emptied(scene) {
  const { game, zone } = openZone(zoneOf(scene));
  Object.assign(game.stage, { spawnQueue: [], waveIndex: zone.waves.length });
  game.fighters = [game.player];

  return { game, zone };
}

// how many px of a reach have no floor within a step of his own, or stand in a face
const bareColumns = (terrain, { x, y }, side, reach) =>
  Array.from({ length: reach }, (_, i) => x + side * (i + 1)).filter(
    (column) =>
      Math.abs(floorBelow(terrain, column, y - STEP_UP) - y) > STEP_UP ||
      isWall(terrain, column, y),
  ).length;

// the px of him, out of the reach his picture has to either side, that hang over a drop
const hangsOut = ({ terrain }, body, [behind, before]) =>
  Math.max(
    bareColumns(terrain, body, body.facing, before),
    bareColumns(terrain, body, -body.facing, behind),
  );

// the ends of every floor a man can stand on in a zone: where it drops or a wall shuts it
function brinksOf({ game, zone }) {
  const found = [];
  for (let x = zone.left + 40; x < zone.right - 40; x += EVERY) {
    const y = floorBelow(game.terrain, x, -Infinity);
    for (const side of [-1, 1]) {
      if (floorBelow(game.terrain, x + side * EVERY, y) - y > STEP_UP) {
        found.push({ x, y, side });
      }
    }
  }

  return found;
}

function layDown(at, kind, { x, y, side }) {
  const { game } = emptied(at);
  const body = spawnRaiderAt(game, kind, { x, y });
  Object.assign(body, { facing: side, state: 'ko', stateTime: 0, koBounced: true, vx: 0 });
  Object.assign(body, { hp: 0, entering: false });
  game.fighters = [game.player, body];
  stand(game, game.player, x - side * 90);
  game.camera.x = x - VIEW_WIDTH / 2;
  for (let i = 0; i < SECOND && !body.removed; i++) {
    tick(game);
  }

  return { game, body };
}

describe('a beaten man on the road to Preah Khan', () => {
  it.each(['wall', 'gallery'])('lies with floor under all of him at every drop of the %s', (at) => {
    const brinks = brinksOf(emptied(at));
    const loose = [];
    expect(brinks.length).toBeGreaterThan(3);

    for (const kind of ['shield', 'runner', 'hauler']) {
      for (const brink of brinks) {
        const { game, body } = layDown(at, kind, brink);
        const reach = LYING_REACH[body.def.sprite] ?? USUAL_REACH;
        const out = body.removed || body.endsAloft ? 0 : hangsOut(game, body, reach);
        if (out > OUT.lying) {
          loose.push(`${kind} from ${brink.x} at ${Math.round(body.x)}: ${out}`);
        }
      }
    }

    expect(loose).toEqual([]);
  });
});

describe('a bulwark on the roofs of the wall', () => {
  beforeEach(() => {
    Math.random = seededRandom(5);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('stands with floor under all of him while the hero is out of his way across a gap', () => {
    const loose = [];

    for (const { x, y, side } of brinksOf(emptied('wall'))) {
      const { game } = emptied('wall');
      const bulwark = spawnRaiderAt(game, 'shield', { x: x - side * 40, y });
      Object.assign(bulwark, { entering: false });
      game.fighters = [game.player, bulwark];
      game.camera.x = x - VIEW_WIDTH / 2;
      let held = 0;
      for (let i = 0; i < 5 * SECOND; i++) {
        stand(game, game.player, x + side * 60);
        Object.assign(game.player, { y: y - 4, hp: game.player.maxHp, invincible: 9 });
        tick(game);
        const stands = !bulwark.airborne && ['idle', 'walk'].includes(bulwark.state);
        const out = stands ? hangsOut(game, bulwark, STANDING_REACH.bulwark) : 0;
        held = out > OUT.standing ? held + 1 : 0;
        if (held === SECOND) {
          loose.push(`from ${x} at ${Math.round(bulwark.x)}: ${out}`);
        }
      }
    }

    expect(loose).toEqual([]);
  });
});
