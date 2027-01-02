import { describe, expect, it } from 'vitest';
import { arenaBounds } from '../../../src/sim/fighters/arena-bounds.js';
import { PREAH_KHAN } from '../../support/preah-khan-route.js';
import { createPlayingGame } from '../../support/test-game.js';

function lockedScreen() {
  const game = createPlayingGame();
  game.arena = { left: 100, right: 484 };

  return game;
}

const enemy = (def, scale = 1) => ({ side: 'enemy', entering: false, x: 300, scale, def });

describe('the edges a fighter is held inside', () => {
  it('hold a raider a step inside the screen', () => {
    expect(arenaBounds(lockedScreen(), enemy({}))).toEqual({ min: 106, max: 478 });
  });

  it("hold a boss half his body's width inside, at his scale", () => {
    expect(arenaBounds(lockedScreen(), enemy({ boss: true }, 1.5))).toEqual({ min: 136, max: 448 });
  });

  it("hold a hero further inside where his zone asks for it, so the screen's edge never halves him", () => {
    const zone = PREAH_KHAN.zones.at(-1);
    const game = createPlayingGame();
    game.missionIndex = PREAH_KHAN.index;
    game.stage.zoneIndex = PREAH_KHAN.zones.indexOf(zone);
    game.arena = { left: zone.left, right: zone.right };
    const hero = { side: 'player', x: zone.right, scale: 1 };

    expect(arenaBounds(game, hero)).toEqual({ min: zone.left + 16, max: zone.right - 16 });
    expect(arenaBounds(game, enemy({}))).toEqual({ min: zone.left + 6, max: zone.right - 6 });
    expect(arenaBounds(lockedScreen(), hero)).toEqual({ min: 106, max: 478 });
  });

  it('keep the second of two heroes short of the first at the end of a boss who asks for it', () => {
    const game = lockedScreen();
    const [first, second] = [478, 478].map((x) => ({ side: 'player', x, scale: 1 }));
    game.partner = second;
    game.boss = { def: { yields: { apart: 26 } } };
    expect(arenaBounds(game, second).max).toBe(478);

    game.boss.yielding = { phase: 'glide' };
    expect(arenaBounds(game, first).max).toBe(478);
    expect(arenaBounds(game, second).max).toBe(477);

    second.x = 300;
    expect(arenaBounds(game, second)).toEqual({ min: 132, max: 452 });

    game.boss.def = { yields: {} };
    expect(arenaBounds(game, second)).toEqual({ min: 106, max: 478 });
  });

  it('keep a long boss walking in until all of him is inside, so the edge never throws him on', () => {
    const game = lockedScreen();
    const long = { ...enemy({ boss: true, halfWidth: 60 }, 1.25), entering: true, x: 120 };
    arenaBounds(game, long);
    expect(long.entering).toBe(true);

    long.x = 180;
    arenaBounds(game, long);
    expect(long.entering).toBe(false);
  });

  it('let a boss at rest lie where he fell when the screen goes on', () => {
    const game = lockedScreen();
    const fallen = { ...enemy({ boss: true }), x: 60, yielding: { phase: 'rest' } };
    expect(arenaBounds(game, fallen).min).toBeLessThan(0);

    fallen.yielding.phase = 'glide';
    expect(arenaBounds(game, fallen).min).toBeGreaterThan(100);
  });

  it('keep a boss rising out of the water coming in until he is up, inside the screen or not', () => {
    const game = lockedScreen();
    const rising = { ...enemy({ boss: true, halfWidth: 60 }, 1.25), entering: true, surfacing: 3 };
    arenaBounds(game, rising);
    expect(rising.entering).toBe(true);

    rising.surfacing = 0;
    arenaBounds(game, rising);
    expect(rising.entering).toBe(false);
  });

  it('hold a long boss by the half width his body gives, so his snout and tail stay in sight', () => {
    const long = enemy({ boss: true, halfWidth: 60 }, 1.25);

    expect(arenaBounds(lockedScreen(), long)).toEqual({ min: 175, max: 409 });
  });

  it('let a flier struck past the edge come back on the wing, and hold one who drifts to it', () => {
    const flier = enemy({ boss: true, flies: { rise: 28 }, halfWidth: 26 }, 1.5);
    const boundsAt = (x) => arenaBounds(lockedScreen(), { ...flier, x });

    expect(boundsAt(137)).toEqual({ min: 139, max: 445 });
    expect(boundsAt(60).min).toBeLessThan(60);
    expect(boundsAt(520).max).toBeGreaterThan(520);
  });
});
