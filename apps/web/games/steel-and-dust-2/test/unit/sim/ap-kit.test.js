import { afterEach, describe, expect, it } from 'vitest';
import { AP_SWOOP, AP_THORNS } from '../../../src/data/ap.js';
import { AP_KIT } from '../../../src/data/enemies/boss-kits/ap.js';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { ENEMY_SPRITES } from '../../../src/data/enemies/enemy-sprites.js';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { moveLength } from '../../../src/data/moves/define-move.js';
import { swoopStart } from '../../../src/sim/bosses/ap-places.js';
import { thinkAp } from '../../../src/sim/brains/enemy/ap.js';
import { runTicks } from '../../support/test-game.js';
import { COURT, apCourt } from '../../support/ap-court.js';

const COMES = 360;
const WHOLE = 594;
const { strips } = ENEMY_SPRITES[ENEMY_TYPES.ap.sprite];

let leave = () => {};
afterEach(() => leave());

// she has come down and met the hero, who cannot fall
function metAp({ share = 1, ...options } = {}) {
  const setting = apCourt(options);
  ({ leave } = setting);
  runTicks(setting.game, COMES);

  const { boss } = setting.game;
  Object.assign(boss, { maxHp: WHOLE, hp: WHOLE * share });
  boss.ai.turn = null;

  return { ...setting, boss };
}

function movesOver(game, boss, count) {
  const made = [];
  let last = null;
  for (let i = 0; i < 6000 && made.length < count; i++) {
    game.player.invincible = 9;
    runTicks(game, 1);
    if (boss.move && boss.move !== last && !boss.move.exposed) {
      made.push({ id: boss.move.id, prey: boss.ai.prey });
    }

    last = boss.move;
  }

  return made;
}

const idsOf = (made) => made.map(({ id }) => id);
const bare = { ...COURT, fences: [], platforms: [] };

describe("the Ap's turns", () => {
  it('come in an order that can be learnt, whatever the dice say', () => {
    const { game, boss } = metAp({ court: bare });

    expect(idsOf(movesOver(game, boss, 8))).toEqual([...AP_KIT.turns, AP_KIT.turns[0]]);
  });

  it('come quicker below half her health, her swoops in twos, her hair twice, once she has shown it and mist lies there', () => {
    const { game, boss } = metAp({ court: bare, share: 0.49 });
    boss.ai.turn = { stage: 'rest', time: 0, next: 0, again: 0, ultReadyAt: 1e9, snags: 0 };

    expect(idsOf(movesOver(game, boss, 6))).toEqual([
      'apTurns',
      'apSwoop',
      'apSwoop',
      'lightsOut',
      'hairLashTwice',
      'apWisps',
    ]);
    expect(game.projectiles.filter(({ kind }) => kind === 'apMist')).toHaveLength(1);
  });

  it('open the last of the fight with her false lights, on her own road only', () => {
    const own = metAp({ share: 0.39 });
    expect(idsOf(movesOver(own.game, own.boss, 2))).toEqual(['apTurns', 'falseLights']);
    leave();

    const other = metAp({ share: 0.39, court: bare });
    other.game.missionIndex = 1;
    expect(idsOf(movesOver(other.game, other.boss, 2))).toEqual(['apTurns', 'apSwoop']);
  });

  it('go for each of two heroes in turn', () => {
    const { game, boss } = metAp({ court: bare, partner: 'ember' });
    game.partner.invincible = 1e9;
    const prey = movesOver(game, boss, 4).map((made) => made.prey);

    expect(new Set([prey[0], prey[1]])).toEqual(new Set([game.player, game.partner]));
    expect(prey[2]).toBe(prey[0]);
    expect(prey[3]).toBe(prey[1]);
  });

  it('wait for a hero who lies on the ground to get up', () => {
    const { game, boss } = metAp({ court: bare });
    for (let i = 0; i < 200; i++) {
      Object.assign(game.player, { state: 'down', stateTime: 0 });
      runTicks(game, 1);
      expect(boss.move).toBeNull();
    }
  });
});

describe('what the Ap picks', () => {
  // what follows a swoop she has passed up
  const NEXT = AP_KIT.turns[AP_KIT.turns.indexOf('apSwoop') + 1];

  const picked = (setting, move) => {
    const { game, boss } = setting;
    const next = AP_KIT.turns.indexOf(move);
    boss.ai.turn = { stage: 'rest', time: 1e3, next, again: 0, ultReadyAt: 0, snags: 0 };
    thinkAp(game, boss, { kit: AP_KIT });

    return boss.ai.turn.move;
  };

  it('keeps her hair for a hero on the court, and leaves one on a ledge to her other moves', () => {
    const setting = metAp({ at: 320 });
    expect(picked(setting, 'hairLash')).toBe('hairLash');

    setting.game.player.y -= 48;
    expect(picked(setting, 'hairLash')).toBe('apWisps');
  });

  it('swoops at a hero under a lintel only over thorns, which draw her in low', () => {
    expect(picked(metAp({ at: 320 }), 'apSwoop')).toBe('apSwoop');
    leave();
    expect(picked(metAp({ at: 320, court: { ...COURT, fences: [] } }), 'apSwoop')).toBe(NEXT);
  });

  it('minds the thorns that have torn her: she swoops only where the way is open', () => {
    const setting = metAp({ at: 192 });
    setting.boss.ai.wary = AP_THORNS.wary;
    expect(picked(setting, 'apSwoop')).toBe(NEXT);

    // over the tops of the canes to a hero up on a lintel
    Object.assign(setting.game.player, { x: setting.left + 320, y: 184 - 48 });
    expect(picked(setting, 'apSwoop')).toBe('apSwoop');

    Object.assign(setting.game.player, { x: setting.left + 192, y: 184 });
    setting.game.fences.forEach((fence) => Object.assign(fence, { hits: 3 }));
    expect(picked(setting, 'apSwoop')).toBe('apSwoop');
  });

  it('forgets them after a few other moves, and swoops at them again', () => {
    const { game, boss } = metAp({ at: 192 });
    const caughtAfter = [];
    let moves = 0;
    let last = null;
    for (let i = 0; i < 3600 && caughtAfter.length < 3; i++) {
      game.player.invincible = 9;
      runTicks(game, 1);
      if (boss.move && boss.move !== last) {
        moves += 1;
        if (boss.move.id === 'apCaught') {
          caughtAfter.push(moves);
          moves = 0;
        }
      }

      last = boss.move;
    }

    // the two others are the swoop itself and its end on the thorns
    expect(caughtAfter.slice(1)).toEqual([AP_THORNS.wary + 2, AP_THORNS.wary + 2]);
  });

  it('comes from the side she is on, whatever stands between, and from the other if she must', () => {
    const { game, left, boss } = metAp({ at: 192 });
    const startOf = (hero, at) => {
      Object.assign(game.player, { x: left + hero });
      Object.assign(boss, { x: left + at });

      return swoopStart(game, boss, game.player).x - left;
    };

    expect(startOf(192, 300)).toBeGreaterThan(300);
    expect(startOf(192, 100)).toBeLessThan(100);
    // no room on the left of a hero by that wall
    expect(startOf(60, 40)).toBeGreaterThan(144);

    boss.ai.wary = 1;
    expect(startOf(132, 200)).toBeLessThan(74);
    expect(swoopStart(game, boss, { ...game.player, x: left + 192 })).toBeNull();
  });
});

// her glide out may carry her on a little
const EDGE = AP_SWOOP.inside - 4;

describe('where the Ap gathers for a swoop', () => {
  it('has her face, and most of her hair, in the picture and under the hearts till she dives', () => {
    const highest = [];
    for (const at of [20, 110, 192, 300, 364]) {
      const { game, zone, boss } = metAp({ at, court: bare });
      for (let i = 0; i < 1500 && highest.length < 400; i++) {
        game.player.invincible = 9;
        runTicks(game, 1);
        if (boss.move?.id === 'apSwoop' && boss.moveTime < boss.move.startup) {
          expect(boss.x - zone.left, `hero at ${at}`).toBeGreaterThanOrEqual(EDGE);
          expect(zone.right - boss.x, `hero at ${at}`).toBeGreaterThanOrEqual(EDGE);
          highest.push(boss.y);
        }
      }

      leave();
    }

    expect(highest.length).toBeGreaterThan(100);
    expect(Math.min(...highest)).toBeGreaterThanOrEqual(80);
  });
});

describe("the Ap's moves", () => {
  const apMoves = Object.values(ENEMY_MOVES).filter(({ beats }) => beats);

  it('are eleven, and none blinks red, sounds the raiders’ warning or strikes unannounced', () => {
    expect(apMoves).toHaveLength(11);
    for (const move of apMoves) {
      expect(move.calm, move.id).toBe(true);
      expect(move.quiet, move.id).toBe(true);
    }

    const tells = [
      ENEMY_MOVES.apSwoop.startup,
      ENEMY_MOVES.hairLash.lashes[0],
      ENEMY_MOVES.hairLashTwice.lashes[1] - ENEMY_MOVES.hairLashTwice.lashes[0],
      ENEMY_MOVES.apWisps.startup,
      ENEMY_MOVES.lightsOut.active,
    ];
    expect(Math.min(...tells)).toBeGreaterThanOrEqual(30);
  });

  it('time every frame of the strip they are drawn from, those only code starts too', () => {
    const shown = {};
    for (const move of apMoves) {
      const steps = move.frameOrder ?? move.frameAt.map((_, frame) => frame);
      const strip = move.strip ?? move.id;
      shown[strip] = Math.max(shown[strip] ?? 0, ...steps.map((step) => step + 1));
      expect(move.frameAt.at(-1), move.id).toBeLessThan(moveLength(move));
    }

    for (const [strip, frames] of Object.entries(shown)) {
      expect(strips[strip].frames, strip).toBe(frames);
    }
  });
});
