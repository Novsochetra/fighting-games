import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { spawnRaiderAt } from '../../../src/sim/stage/spawn-enemy.js';
import { indexOf, mission } from '../../support/river-crew.js';
import { routeGame, startAt } from '../../support/route-walker.js';
import { seededRandom } from '../../support/seeded-random.js';
import { press, runTicks, tap } from '../../support/test-game.js';

const originalRandom = Math.random;

beforeEach(() => {
  Math.random = seededRandom(2525);
});

afterEach(() => {
  Math.random = originalRandom;
});

function chase(scene, { kind, from, hero, ticks }) {
  const { game, at } = routeGame('neakPean', indexOf(scene));
  startAt(game, at(hero));
  game.camera.x = at(hero) - 192;

  const { player } = game;
  const raider = spawnRaiderAt(game, kind, { x: at(from), y: groundAt(game.terrain, at(from)) });
  let nearest = Infinity;
  for (let i = 0; i < ticks; i++) {
    Object.assign(player, { hp: player.maxHp, invincible: 9 });
    game.stage.spawnQueue = [];
    runTicks(game, 1);
    nearest = Math.min(nearest, Math.abs(raider.x - player.x));
  }

  return nearest;
}

describe("the raiders' way through the broken sluice", () => {
  it.each(['knife', 'poler', 'assassin'])(
    'is climbed out of by a %s, who does not run on the spot at its left wall',
    (kind) => {
      expect(chase('edge', { kind, from: 440, hero: 330, ticks: 420 })).toBeLessThan(36);
    },
  );
});

function roomLeft(scene) {
  const index = indexOf(scene);
  const { game, zone } = routeGame('neakPean', index);
  const { at } = zone.waves.at(-1);
  startAt(game, at - 40);
  game.stage.waveIndex = zone.waves.length - 2;
  game.covers.forEach((cover) => Object.assign(cover, { hider: null }));

  const { player } = game;
  press(game, 'right');
  for (let i = 0; i < 400 && !game.fighters.some(({ side }) => side === 'enemy'); i++) {
    const wall = groundAt(game.terrain, player.x + 14) < player.y - 8;
    const gap = groundAt(game.terrain, player.x + 14) > player.y + 24;
    if ((wall || gap) && !player.airborne) {
      tap(game, 'jump');
    } else {
      runTicks(game, 1);
    }
  }

  return zone.right - player.x;
}

describe('the last wave of a zone', () => {
  it.each(['edge', 'pools'])('of the %s meets a hero who runs on well before the wall', (scene) => {
    expect(roomLeft(scene)).toBeGreaterThan(200);
  });
});

describe('the first Prow Bearer, who is met by himself', () => {
  // the hero stands at the dugout the next fight's diver hides under, as one who has run on does
  function atTheDugout(waveIndex) {
    const { game, zone } = routeGame('neakPean', indexOf('edge'));
    const cover = game.covers.find(({ claim }) => claim?.zone === game.stage.zoneIndex);
    startAt(game, cover.x - 20);
    game.arena = { left: zone.left, right: zone.right };
    game.stage.waveIndex = waveIndex;
    spawnRaiderAt(game, 'prow', { x: zone.right - 40, y: groundAt(game.terrain, zone.right - 40) });

    for (let i = 0; i < 90; i++) {
      Object.assign(game.player, { hp: game.player.maxHp, invincible: 9 });
      runTicks(game, 1);
    }

    return cover;
  }

  it('has nobody leap out of the next fight’s cover behind the hero while he stands', () => {
    const { waves } = mission.zones[indexOf('edge')];
    const prow = waves.findIndex(({ alone }) => alone);

    expect(atTheDugout(prow).hider).not.toBeNull();
    expect(atTheDugout(prow - 1).hider).toBeNull();
  });
});
