import { describe, expect, it } from 'vitest';
import { ENEMY_SPRITES } from '../../../src/data/enemies/enemy-sprites.js';
import { falseNagaEndFrame } from '../../../src/sim/bosses/false-naga-end-frames.js';
import { isYetToFree } from '../../../src/sim/bosses/false-naga-chest.js';
import { hurtBox } from '../../../src/sim/combat/boxes.js';
import { knockOut } from '../../../src/sim/combat/knock-out.js';
import { enemyAnimation } from '../../../src/sim/enemy-animation.js';
import { runTicks } from '../../support/test-game.js';
import { PLACE, itIsUp, playMove } from '../../support/false-naga-game.js';

const LONGEST = 900;
const BURST = 'falseNagaBurst';

function breakIt(options, before = () => {}) {
  const { game, boss, heard } = itIsUp(options);
  before(game, boss);
  heard.length = 0;
  knockOut(game, boss, 1);

  const phases = {};
  const swells = [];
  const bursts = new Set();
  let { facing } = boss;
  let turned = 0;
  for (let i = 0; i < LONGEST && boss.yielding.phase !== 'rest'; i++) {
    const { phase } = boss.yielding;
    runTicks(game, 1);
    turned += boss.facing === facing ? 0 : 1;
    facing = boss.facing;
    game.summons.filter(({ sprite }) => sprite === BURST).forEach((burst) => bursts.add(burst));
    if (phase === 'falseNagaSlides' && boss.pool.swell) {
      swells.push(boss.pool.swell.high);
    }

    phases[phase] ??= { ticks: 0, frames: [], sounds: new Set() };
    phases[phase].ticks++;
    if (boss.yielding.phase === phase) {
      phases[phase].frames.push(enemyAnimation(boss, ENEMY_SPRITES.falseNaga).join(' '));
    }

    heard.splice(0).forEach((key) => phases[phase].sounds.add(key));
  }

  return { game, boss, phases, turned, swells, bursts: bursts.size };
}

describe('the end of the False Naga', () => {
  it('jolts, goes dark light by light, falls over the kerb, lies there and slides under', () => {
    const { phases } = breakIt({ at: 'middle' });

    expect(phases.falseNagaJolts.sounds).toContain('falseNagaJolts');
    expect(phases.falseNagaDarkens.sounds).toContain('falseNagaGoesOut');
    expect(phases.falseNagaFalls.sounds).toContain('falseNagaFalls');
    expect(phases.falseNagaSlides.sounds).toContain('falseNagaSlides');
    expect(phases.falseNagaFrees.sounds).toContain('falseNagaFrees');
    expect(new Set(phases.falseNagaDarkens.frames)).toEqual(new Set(['end 0', 'end 1', 'end 2']));
    expect(new Set(phases.falseNagaFalls.frames)).toEqual(new Set(['end 3', 'end 4', 'end 5']));
    expect(new Set(phases.falseNagaLies.frames)).toEqual(new Set(['end 5']));
    expect(new Set(phases.falseNagaSlides.frames)).toEqual(new Set(['end 5', 'end 6', 'end 7']));
  });

  it.each([
    ['left', 190, 1],
    ['middle', 60, -1],
    ['middle', 190, 1],
    ['right', 60, -1],
    ['right', 310, 1],
  ])('falls the way it faced as it was broken: %s, with the hero at %i', (at, hero, side) => {
    const { boss, turned } = breakIt({ at, hero });

    expect([boss.facing, turned]).toEqual([side, 0]);
  });

  it('comes about only where its head has no room to fall, and then bowed, its hood shut', () => {
    const { boss, turned, phases } = breakIt({ at: 'left', hero: 20 });

    expect([boss.facing, turned]).toEqual([1, 1]);
    expect(phases.falseNagaJolts.frames.slice(0, 5)).toContain('rise 0');
  });

  it('never holds one drawing long as it breaks, and is thrown about by a burst after a burst', () => {
    const { phases, bursts } = breakIt({ at: 'middle' });
    const { frames: all } = phases.falseNagaJolts;
    // the last blow itself stands still a moment, as each one of the game does
    const frames = all.slice(all.findIndex((frame) => frame !== all[0]));
    const longest = frames.reduce(
      ({ held, most }, frame, i) => {
        const now = frame === frames[i - 1] ? held + 1 : 1;

        return { held: now, most: Math.max(most, now) };
      },
      { held: 0, most: 0 },
    ).most;

    // it is seen slowed down three times at first
    expect(longest).toBeLessThanOrEqual(15);
    expect(bursts).toBeGreaterThanOrEqual(6);
  });

  it('has the pool stand up round it as it goes under, and fall in over it', () => {
    const { swells } = breakIt({ at: 'middle' });

    expect(Math.max(...swells)).toBeGreaterThan(0.3);
    expect(swells[swells.length - 1]).toBeLessThan(0.1);
  });

  it('goes off in fire at each burst, its plates out of it, and the last two in the large one', () => {
    const { game, boss } = itIsUp({ at: 'middle' });
    knockOut(game, boss, 1);
    const fires = new Map();
    while (['falseNagaStops', 'falseNagaJolts'].includes(boss.yielding.phase)) {
      runTicks(game, 1);
      game.summons
        .filter(({ sprite }) => ['falseNagaFlash', 'falseNagaFire', BURST].includes(sprite))
        .forEach((burst) => fires.set(burst, burst.sprite));
    }

    const shown = [...fires.values()];
    const count = (name) => shown.filter((sprite) => sprite === name).length;
    expect([shown[0], count('falseNagaFire')]).toEqual(['falseNagaFlash', 2]);
    expect(count('falseNagaFlash') + count('falseNagaFire')).toBe(count(BURST));
  });

  it('never stands up again as it goes under', () => {
    const { game, boss } = itIsUp({ at: 'middle' });
    knockOut(game, boss, 1);
    while (boss.yielding.phase !== 'falseNagaSlides') {
      runTicks(game, 1);
    }

    const sunk = [];
    while (boss.yielding.phase === 'falseNagaSlides') {
      sunk.push(boss.pool.sunk);
      runTicks(game, 1);
    }

    expect(sunk).toEqual([...sunk].sort((one, other) => one - other));
  });

  it('is shown with every light painted dark from its fall on', () => {
    const { game, boss } = itIsUp();
    knockOut(game, boss, 1);
    const shown = {};
    while (boss.yielding.phase !== 'rest') {
      const [strip, frame] = falseNagaEndFrame(boss);
      (shown[boss.yielding.phase] ??= new Set()).add(`${strip} ${frame}`);
      runTicks(game, 1);
    }

    const isDark = (name) => /^end [4-9]$/.test(name);
    expect([...shown.falseNagaJolts].some(isDark)).toBe(false);
    expect([...shown.falseNagaLies].every(isDark)).toBe(true);
    expect([...shown.falseNagaSlides].every(isDark)).toBe(true);
  });

  it('lies still a good while before it slides, and is through with it all in nine seconds', () => {
    const { phases } = breakIt({ at: 'middle' });
    const all = Object.values(phases).reduce((total, { ticks }) => total + ticks, 0);

    expect(phases.falseNagaLies.ticks).toBeGreaterThanOrEqual(30);
    expect(all).toBeGreaterThan(300);
    expect(all).toBeLessThan(540);
  });

  it('cannot be struck any more, and is gone from sight before the water rises', () => {
    const { game, boss } = itIsUp({ at: 'left' });
    knockOut(game, boss, 1);
    while (boss.yielding.phase !== 'falseNagaFrees') {
      runTicks(game, 1);
      expect(hurtBox(boss)).toBeNull();
    }

    expect(boss.pool.sunk).toBeGreaterThanOrEqual(96);
  });

  it('comes up again to break when the last blow falls as it goes under', () => {
    const { phases } = breakIt({ at: 'right', hero: 60 }, (game, boss) =>
      playMove(game, boss, 'deepGlide', 24),
    );

    expect(Object.keys(phases).slice(0, 3)).toEqual([
      'falseNagaStops',
      'falseNagaComesUp',
      'falseNagaJolts',
    ]);
  });

  it('is called still only once it has slid under and the water comes up', () => {
    const { game, boss } = itIsUp({ at: 'middle' });
    const { banner, sub } = boss.def.yields;
    knockOut(game, boss, 1);
    while (boss.yielding.phase !== 'falseNagaFrees') {
      expect(game.banner?.text).not.toBe(banner);
      runTicks(game, 1);
    }

    runTicks(game, 2);
    expect(game.banner).toMatchObject({ text: banner, sub });
  });

  it('holds up the loot time until the freed water has set the chest down', () => {
    const { game, boss } = itIsUp({ at: 'middle' });
    knockOut(game, boss, 1);
    let waited = 0;
    while (isYetToFree(game) && waited < LONGEST) {
      runTicks(game, 1);
      waited++;
    }

    expect(boss.yielding.phase).toBe('falseNagaFrees');
    expect(game.chests).toHaveLength(1);
  });

  it('falls where it stood, at the edge of the stones it has before it, and is dragged back from there', () => {
    for (const at of ['left', 'middle', 'right']) {
      const { game, boss } = itIsUp({ at, hero: 60 });
      knockOut(game, boss, 1);
      while (boss.yielding.phase !== 'falseNagaSlides') {
        runTicks(game, 1);
      }

      expect(boss.x, at).toBeCloseTo(PLACE[at], 0);
      runTicks(game, 60);
      expect((PLACE[at] - boss.x) * boss.facing, at).toBeGreaterThan(10);
    }
  });
});
