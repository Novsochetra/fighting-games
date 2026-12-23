import { afterAll, afterEach, beforeEach, describe, expect, it } from 'vitest';
import { DERRICK } from '../../../src/data/derricks.js';
import { LAMPS } from '../../../src/data/lamps.js';
import { LURE, SPOOKED } from '../../../src/data/lure.js';
import { SLAB } from '../../../src/data/slabs.js';
import { createFighter } from '../../../src/sim/fighters/create-fighter.js';
import { blockAt } from '../../../src/sim/hazards/derrick-swing.js';
import { strikeBreakable } from '../../../src/sim/hazards/breakables.js';
import { floorBelow, groundAt } from '../../../src/sim/stage/terrain.js';
import { tick } from '../../../src/sim/tick.js';
import {
  COURT_ZONE,
  HALL_ZONE,
  TERRACE_ZONE,
  herGame,
  herRoad,
  placeHero,
} from '../../support/her-road.js';
import { seededRandom } from '../../support/seeded-random.js';
import { press, release, runTicks, tap } from '../../support/test-game.js';

const originalRandom = Math.random;
const { leave } = herRoad();

const raidersOf = (game) => game.fighters.filter(({ side }) => side === 'enemy');

function runRight(game, ticks, each = () => {}) {
  game.input.held.right = true;
  for (let i = 0; i < ticks; i++) {
    game.fighters = [game.player];
    game.stage.spawnQueue = [];
    tick(game);
    each();
  }

  game.input.held.right = false;
}

function stand(game, ticks) {
  for (let i = 0; i < ticks; i++) {
    game.fighters = [game.player];
    tick(game);
  }
}

beforeEach(() => {
  Math.random = seededRandom(909);
});

afterEach(() => {
  Math.random = originalRandom;
});

afterAll(leave);

describe('a hall her light goes through', () => {
  it('has her ahead of a running hero all the way, never overtaken, and out by the wall', () => {
    const { game } = herGame(HALL_ZONE, 40);
    const [lure] = game.lures;
    const gaps = [];
    const seen = new Set();
    for (let i = 0; i < 2400 && lure.state !== 'gone'; i++) {
      runRight(game, 1);
      for (const jar of game.breakables.filter(({ x }) => Math.abs(x - game.player.x) < 20)) {
        strikeBreakable(game, jar);
      }

      seen.add(lure.state);
      if (lure.state === 'drifting' || lure.state === 'waiting') {
        gaps.push(lure.x - game.player.x);
      }
    }

    expect([...seen]).toEqual(expect.arrayContaining(['drifting', 'waiting', 'leaving', 'gone']));
    expect(Math.min(...gaps)).toBeGreaterThan(LURE.least);
  });

  it('has its lamps gutter as she passes, and burn again after her', () => {
    const { game, sounds } = herGame(HALL_ZONE, 40);
    const [first] = game.lamps;
    let worst = 0;
    runRight(game, 160, () => {
      worst = Math.max(worst, first.troubled);
    });
    expect(worst).toBeGreaterThan(0.4);
    expect(sounds).toContain('lampGutter');

    runRight(game, 200);
    expect(first.troubled).toBe(0);
  });

  it('is slower to cross where it is flooded, but for one who dashes or jumps', () => {
    const cross = (wade) => {
      const { game, zone } = herGame(HALL_ZONE, 310);
      game.breakables = [];
      game.wading.spans = wade ? game.wading.spans : [];
      let ticks = 0;
      while (game.player.x < zone.left + 410 && ticks < 400) {
        runRight(game, 1);
        ticks++;
      }

      return ticks;
    };

    const [dry, wet] = [cross(false), cross(true)];
    expect(wet / dry).toBeGreaterThan(1.4);
    expect(wet / dry).toBeLessThan(1.8);
  });

  it('sounds wet under his feet, and dry again on the bank', () => {
    const { game, sounds } = herGame(HALL_ZONE, 320);
    runRight(game, 40);
    expect(sounds).toContain('wetStep');
    expect(sounds).not.toContain('step');

    runRight(game, 60);
    sounds.length = 0;
    runRight(game, 40);
    expect(sounds).toContain('step');
    expect(sounds).not.toContain('wetStep');
  });
});

describe('a raider who loses his nerve', () => {
  it('runs past the hero and off the screen, over a wall in his way, and the wave counts him out', () => {
    const { game, zone } = herGame(HALL_ZONE, 560);
    game.arena = { left: zone.left + 380, right: zone.left + 764 };
    game.camera.x = zone.left + 380;
    Object.assign(game.stage, { waveIndex: zone.waves.length - 1, spawnQueue: [] });
    const at = zone.left + 700;
    const raider = createFighter('enemy', 'knife', at, groundAt(game.terrain, at));
    game.fighters.push(raider);
    game.player.invincible = 9999;
    const [lure] = game.lures;
    Object.assign(lure, { state: 'waiting', stop: 1, glow: 1, x: at, y: raider.y - 30 });

    Math.random = () => 0.2;
    runTicks(game, 2);
    expect(raider.spooked).toBeTruthy();

    Math.random = seededRandom(5);
    const { score } = game;
    runTicks(game, 260);
    expect(raidersOf(game)).toEqual([]);
    expect(game.score).toBeGreaterThanOrEqual(score + SPOOKED.score);
    runTicks(game, 80);
    expect(game.stage.zoneIndex).toBe(TERRACE_ZONE);
  });
});

describe('a terrace under a swinging block', () => {
  it('is safe till the fight begins, then crossed by the block for as long as it lasts', () => {
    const { game } = herGame(TERRACE_ZONE, 20);
    const [derrick] = game.derricks;
    stand(game, 60);
    expect(derrick.state).toBe('still');

    placeHero(game, derrick.x - 130);
    stand(game, DERRICK.loosed + 40);
    expect(derrick.state).toBe('swinging');
    expect(game.player.hp).toBe(game.player.maxHp);
  });

  it('knocks down a hero who stands in its way', () => {
    const { game } = herGame(TERRACE_ZONE, 130);
    const [derrick] = game.derricks;
    stand(game, DERRICK.loosed + derrick.beat);
    placeHero(game, derrick.x);
    stand(game, derrick.beat);
    expect(game.player.hp).toBeLessThan(game.player.maxHp);
  });

  // the hero sets off toward the block at every moment of its beat; does he come by it unhurt?
  function comesBy(wait, meet) {
    const { game } = herGame(TERRACE_ZONE, 150);
    const [derrick] = game.derricks;
    stand(game, DERRICK.loosed + derrick.beat + wait);
    const { hp } = game.player;
    runRight(game, 120, () => meet(game, blockAt(derrick)));

    return game.player.hp === hp && game.player.x > derrick.x + derrick.reach;
  }

  const waits = Array.from({ length: 20 }, (_, i) => i * 10);

  it('lets those by who come as it swings away or hangs, and stops the others', () => {
    const by = waits.filter((wait) => comesBy(wait, () => {}));

    expect(by.length).toBeGreaterThan(waits.length * 0.3);
    expect(by.length).toBeLessThan(waits.length * 0.7);
  });

  it('is jumped by a hero who watches it come', () => {
    const by = waits.filter((wait) =>
      comesBy(wait, (game, block) => {
        const gap = block.x - game.player.x;
        if (gap > 0 && gap < 44 - block.speed * 8 && !game.player.airborne) {
          press(game, 'jump');
        } else {
          release(game, 'jump');
        }
      }),
    );

    expect(by.length).toBeGreaterThan(waits.length * 0.7);
  });
});

describe('the weak stone of a roof', () => {
  const roofGame = () => {
    const { game, zone } = herGame(TERRACE_ZONE, 560);
    game.arena = { left: zone.left, right: zone.right };
    Object.assign(game.stage, { waveIndex: 0 });
    game.fighters = [game.player];

    return { game, zone, slab: game.slabs[0] };
  };

  it('cracks under whoever runs over it, and goes only once he is past', () => {
    const { game, slab } = roofGame();
    runRight(game, 70);

    expect(slab.state).toBe('breaking');
    expect(game.player.x).toBeGreaterThan(slab.x + slab.halfWidth);
    expect(game.player.y).toBe(slab.y);
  });

  it('drops the hero who dives on it into the bay, where he lands on his feet and can climb out', () => {
    const { game, slab } = roofGame();
    Object.assign(game.player, { x: slab.x, y: slab.y });
    game.ultMeter = 100;
    tap(game, 'jump');
    stand(game, 10);
    press(game, 'down');
    tap(game, 'heavy');
    release(game, 'down');
    stand(game, 24);
    expect(slab.state).toBe('cracking');

    const { hp } = game.player;
    stand(game, SLAB.crack + 60);
    expect(floorBelow(game.terrain, slab.x, 0)).toBe(slab.y + 80);
    expect(game.player).toMatchObject({ y: slab.y + 80, hp, airborne: false });
  });
});

describe('the court', () => {
  it('goes dark lamp by lamp from the right, the gate waiting for the end', () => {
    const { game, sounds } = herGame(COURT_ZONE, 100);
    const court = game.lamps.filter(({ zone }) => zone === COURT_ZONE);
    const lit = () => court.filter(({ lit: share }) => share > 0).map(({ place }) => place);
    const seen = [];
    for (let i = 0; i < LAMPS.courtAfter + 3 * LAMPS.courtEvery + 4; i++) {
      stand(game, 1);
      if (`${seen.at(-1)}` !== `${lit()}`) {
        seen.push(lit());
      }
    }

    expect(seen).toEqual([[0, 1, 2], [0, 1], [0], []]);
    expect(sounds.filter((key) => key === 'lampOut')).toHaveLength(3);
  });
});
