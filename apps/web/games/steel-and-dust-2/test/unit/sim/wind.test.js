import { afterEach, describe, expect, it } from 'vitest';
import { layoutWind } from '../../../src/data/missions/wind-layout.js';
import { updateWind, windState } from '../../../src/sim/stage/wind.js';
import { missionOf } from '../../../src/sim/stage/mission.js';
import { GROUND_Y } from '../../../src/config.js';
import { calmGale, raiseGale } from '../../../src/sim/stage/gale.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { createPlayingGame } from '../../support/test-game.js';

// a game on a road of one zone with this wind, its screen locked; the road is taken off the list
// again after each test
function windyGame(wind) {
  const game = createPlayingGame();
  const zone = { ...missionOf(game).zones[0], wind: layoutWind(wind, 0) };
  game.missionIndex = MISSIONS.length;
  MISSIONS.push({ ...missionOf({ missionIndex: 0 }), zones: [zone] });
  game.arena = { left: 0, right: 384 };

  return game;
}

const MISSION_COUNT = MISSIONS.length;

describe('the wind of a zone', () => {
  afterEach(() => {
    MISSIONS.length = MISSION_COUNT;
  });

  it('is calm, warns, then gusts on its own beat', () => {
    const game = windyGame({ strength: 1, period: 100, gust: 20, warn: 30, cover: [[0, 40]] });

    game.tickCount = 10;
    expect(windState(game).phase).toBe('calm');

    game.tickCount = 60;
    expect(windState(game).phase).toBe('warning');

    game.tickCount = 90;
    expect(windState(game)).toMatchObject({ phase: 'gusting', strength: 1 });
  });

  it('pushes whoever stands in the open toward +x, and not under cover or in the air', () => {
    const game = windyGame({ strength: 2, period: 100, gust: 20, warn: 30, cover: [[0, 40]] });

    game.tickCount = 90;
    game.player.x = 100;

    updateWind(game);
    expect(game.player.x).toBe(102);

    game.player.x = 20;
    updateWind(game);
    expect(game.player.x).toBe(20);

    Object.assign(game.player, { x: 100, airborne: true });
    updateWind(game);
    expect(game.player.x).toBe(100);

    Object.assign(game.player, { x: 100, airborne: false, invincible: 30 });
    updateWind(game);
    expect(game.player.x).toBe(100);
  });

  it('pushes toward -x where its strength is below nothing, and says which way it goes', () => {
    const game = windyGame({ strength: -2, period: 100, gust: 20, warn: 30 });

    game.tickCount = 60;
    expect(windState(game)).toMatchObject({ phase: 'warning', side: -1, age: 10, since: 10 });

    game.tickCount = 90;
    game.player.x = 100;
    updateWind(game);
    expect(game.player.x).toBe(98);
    expect(windState(game)).toMatchObject({ side: -1, age: 10, since: 40 });
  });

  it('is heard once, as it is seen coming, where it has a sound', () => {
    const game = windyGame({ strength: -1, period: 100, gust: 20, warn: 30, sound: 'sandGust' });
    const heard = [];
    game.io.sfx = (key) => heard.push(key);

    for (let tick = 0; tick < 100; tick++) {
      game.tickCount = tick;
      updateWind(game);
    }

    expect(heard).toEqual(['sandGust']);
  });

  it('is heard a little late when slow motion passes over its first tick, but never halfway', () => {
    const game = windyGame({ strength: -1, period: 100, gust: 20, warn: 30, sound: 'sandGust' });
    const heard = [];
    game.io.sfx = () => heard.push(game.tickCount);

    for (const tick of [49, 52, 55, 80, 170, 175]) {
      game.tickCount = tick;
      updateWind(game);
    }

    expect(heard).toEqual([52]);
  });

  it('leaves a posted raider at his post, and whoever stands lower than it blows', () => {
    const wind = { strength: -1, period: 100, gust: 20, warn: 30, above: 40 };
    const game = windyGame({ ...wind, sparesFooting: true });
    game.tickCount = 90;

    Object.assign(game.player, { x: 100, y: GROUND_Y - 48 });
    updateWind(game);
    expect(game.player.x).toBe(99);

    Object.assign(game.player, { x: 100, y: GROUND_Y - 48, posted: { zone: 0, wave: 0 } });
    updateWind(game);
    Object.assign(game.player, { posted: null, y: GROUND_Y - 8 });
    updateWind(game);
    expect(game.player.x).toBe(100);
  });
});

describe('the wind at a wall and over a lake', () => {
  const heights = (stepAt, [low, high]) =>
    new Int16Array(400).map((_, x) => (x < stepAt ? high : low));
  const blownOn = (terrain, x, sparesFooting = true) => {
    const game = windyGame({ strength: -2, period: 100, gust: 20, warn: 30, sparesFooting });
    Object.assign(game, { terrain, tickCount: 90 });
    Object.assign(game.player, { x, y: GROUND_Y });
    updateWind(game);

    return game.player.x;
  };

  afterEach(() => {
    MISSIONS.length = MISSION_COUNT;
  });

  it('lifts nobody up a wall', () => {
    const terrain = { heights: heights(100, [GROUND_Y, GROUND_Y - 64]), platforms: [], water: [] };

    expect(blownOn(terrain, 101)).toBe(101);
    expect(blownOn(terrain, 120)).toBe(118);
  });

  it('lifts him where it does not spare his footing, as on Preah Vihear', () => {
    const terrain = { heights: heights(100, [GROUND_Y, GROUND_Y - 64]), platforms: [], water: [] };

    expect(blownOn(terrain, 101, false)).toBe(99);
  });

  it('takes nobody off a deck over a lake, but does blow him over a cliff', () => {
    const deck = { x: 100, y: GROUND_Y, width: 60 };
    const over = (water) => ({
      heights: heights(400, [GROUND_Y, 316]),
      platforms: [deck],
      water: [{ from: 0, to: 400, level: 200, ...water }],
    });

    expect(blownOn(over({ lake: true }), 101)).toBe(101);
    expect(blownOn(over({ lake: true }), 130)).toBe(128);
    expect(blownOn(over({ air: true }), 101)).toBe(99);
  });
});

describe("a boss's gale", () => {
  const boss = { facing: -1, state: 'attack' };
  const move = { gale: { strength: 0.5, ticks: 100, warn: 20 } };

  afterEach(() => {
    MISSIONS.length = MISSION_COUNT;
  });

  function galeAt(tick, wind = { strength: 0, cover: [[0, 40]] }) {
    const game = windyGame(wind);
    game.tickCount = 1000;
    raiseGale(game, { ...boss }, move);
    game.tickCount = 1000 + tick;

    return game;
  }

  it('blows the way he faces after its warning, whatever the zone does, and ends', () => {
    expect(windState(galeAt(5))).toMatchObject({ phase: 'warning', side: -1, since: 5 });
    expect(windState(galeAt(60))).toMatchObject({ phase: 'gusting', strength: -0.5, since: 60 });
    expect(windState(galeAt(121)).phase).toBe('calm');
  });

  it("spares who stands in the zone's cover, and blows on a road with no wind too", () => {
    const game = galeAt(60);
    game.player.x = 100;
    updateWind(game);
    expect(game.player.x).toBe(99.5);

    game.player.x = 30;
    updateWind(game);
    expect(game.player.x).toBe(30);

    const bare = galeAt(60);
    delete MISSIONS[bare.missionIndex].zones[0].wind;
    bare.player.x = 30;
    updateWind(bare);
    expect(bare.player.x).toBe(29.5);
  });

  it('falls with him, or as he lets it go', () => {
    const game = galeAt(60);
    game.gale.boss.state = 'ko';
    expect(windState(game).phase).toBe('calm');

    const calmed = galeAt(60);
    calmGale(calmed);
    expect(windState(calmed).phase).toBe('calm');
  });
});
