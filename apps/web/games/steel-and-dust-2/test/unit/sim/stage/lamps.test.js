import { describe, expect, it } from 'vitest';
import { LAMPS } from '../../../../src/data/lamps.js';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { createLamps, isCourtLit, lampOf, updateLamps } from '../../../../src/sim/stage/lamps.js';
import { createLures, updateLures } from '../../../../src/sim/stage/lure.js';
import { createLootGame, soundKeys } from '../../../support/loot-game.js';

const LEFT = 300;
const at = (place, x, over = {}) => ({ zone: 0, left: LEFT, place, x, y: 140, ...over });

function lampGame(lamps) {
  const { game, sounds } = createLootGame();
  game.stage.zoneIndex = 0;
  game.lamps = createLamps(lamps);
  game.lures = [];

  return { game, sounds };
}

function run(game, ticks) {
  for (let i = 0; i < ticks; i++) {
    updateLamps(game);
  }
}

const herLight = (x, y = 140) => ({ state: 'waiting', x, y, glow: 1 });

describe('a lamp her light comes near', () => {
  it('takes fright quickly, with a flap of its flame, and gets over it slowly', () => {
    const { game, sounds } = lampGame([at(0, 400), at(1, 600)]);
    game.lures = [herLight(410)];
    run(game, 20);

    expect(game.lamps[0].troubled).toBeGreaterThan(0.95);
    expect(game.lamps[1].troubled).toBe(0);
    expect(soundKeys(sounds)).toEqual(['lampGutter']);

    game.lures = [];
    run(game, 20);
    expect(game.lamps[0].troubled).toBeGreaterThan(0.4);
    run(game, 40);
    expect(game.lamps[0].troubled).toBe(0);
    expect(game.lamps[0].lit).toBe(1);
  });

  it('is troubled less the further she is, and not at all past her reach', () => {
    const { game } = lampGame([at(0, 400), at(1, 455), at(2, 491)]);
    game.lures = [herLight(400)];
    run(game, 60);
    const [near, half, far] = game.lamps.map(({ troubled }) => troubled);

    expect(near).toBeGreaterThan(half);
    expect(half).toBeGreaterThan(0.2);
    expect(far).toBe(0);
  });
});

describe('lamps she waits by', () => {
  const MINUTE = 60 * 60;

  // the hero stands still while she breathes at her stop, a lamp every 12 w along her way
  function guttersIn(ticks) {
    const places = Array.from({ length: 30 }, (_, i) => at(i, 440 + i * 12));
    const { game, sounds } = lampGame(places);
    const stops = [{ x: 600, y: 130, until: 'loot' }];
    game.breakables = [{ x: 600, broken: false }];
    game.lures = createLures([{ zone: 0, from: 560, stops, out: 1200 }]);
    game.player.x = 440;
    for (let i = 0; i < ticks; i++) {
      updateLures(game);
      updateLamps(game);
    }

    return sounds.filter(({ key }) => key === 'lampGutter').map(({ x }) => x);
  }

  it('are heard to gutter once each, however long she breathes there', () => {
    const heard = guttersIn(MINUTE);

    expect(heard.length).toBeGreaterThan(6);
    expect(new Set(heard).size).toBe(heard.length);
  });

  it('are heard again once she has gone and come back', () => {
    const { game, sounds } = lampGame([at(0, 400)]);
    for (const x of [410, 600, 410]) {
      game.lures = [herLight(x)];
      run(game, 60);
    }

    expect(soundKeys(sounds)).toEqual(['lampGutter', 'lampGutter']);
  });
});

describe("the court's lamps", () => {
  const court = [at(0, 340, { turn: 2 }), at(1, 440, { turn: 1 }), at(2, 540, { turn: 0 })];
  const alight = (game) => game.lamps.filter(({ lit }) => lit > 0).map(({ place }) => place);

  it('all burn for three seconds, then go out one by one from the right', () => {
    const { game, sounds } = lampGame(court);
    run(game, LAMPS.courtAfter);
    expect(LAMPS.courtAfter).toBe(180);
    expect(game.lamps.every(({ lit }) => lit === 1)).toBe(true);

    run(game, LAMPS.gutter);
    expect(alight(game)).toEqual([0, 1]);
    run(game, LAMPS.courtEvery);
    expect(alight(game)).toEqual([0]);
    expect(isCourtLit(game, { left: LEFT })).toBe(true);
    run(game, LAMPS.courtEvery);
    expect(alight(game)).toEqual([]);
    expect(isCourtLit(game, { left: LEFT })).toBe(false);
    expect(soundKeys(sounds)).toEqual(['lampOut', 'lampOut', 'lampOut']);
  });

  it('wait while the heroes are elsewhere', () => {
    const { game } = lampGame(court);
    game.stage.zoneIndex = 1;
    run(game, LAMPS.courtAfter * 2);

    expect(alight(game)).toEqual([0, 1, 2]);
  });

  it('startle the fireflies away as the first one goes', () => {
    const { game } = lampGame(court);
    game.missionIndex = MISSIONS.findIndex(({ theme }) => theme === 'bayon');
    run(game, LAMPS.courtAfter);
    expect(game.particles).toEqual([]);
    run(game, 1);

    const flies = game.particles.filter(({ kind }) => kind === 'firefly');
    const right = flies.filter(({ x }) => x > LEFT + 192 + 8);
    expect(flies).toHaveLength(22);
    expect(right.every(({ vx }) => vx > 0)).toBe(true);
    run(game, 10);
    expect(game.particles).toHaveLength(flies.length);
  });
});

describe("the gate's lamp", () => {
  it('is dark till she is beaten and has come to rest, then it is lit', () => {
    const { game, sounds } = lampGame([at('gate', 640)]);
    const gate = lampOf(game, { left: LEFT, place: 'gate' });
    run(game, 400);
    expect(gate.lit).toBe(0);

    game.lootTime = 1;
    game.boss = { def: {}, yielding: { phase: 'bow', time: 0 } };
    run(game, 60);
    expect(gate.lit).toBe(0);

    game.boss.yielding.phase = 'rest';
    run(game, LAMPS.kindle + 1);
    expect(gate.lit).toBe(1);
    expect(soundKeys(sounds)).toEqual(['lampLit']);
  });

  it('takes light without a sound of its own where her end has one for it', () => {
    const { game, sounds } = lampGame([at('gate', 640)]);
    const yields = { ends: 'ap' };
    Object.assign(game, { lootTime: 1, boss: { def: { yields }, yielding: { phase: 'rest' } } });
    run(game, LAMPS.kindle + 1);

    expect(game.lamps[0].lit).toBe(1);
    expect(soundKeys(sounds)).toEqual([]);
  });
});
