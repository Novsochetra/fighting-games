import { describe, expect, it } from 'vitest';
import { FALSE_NAGA_POINTS } from '../../../src/data/enemies/false-naga-sheet.js';
import { BOSS_KITS } from '../../../src/data/enemies/boss-kits/index.js';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { biteFor } from '../../../src/sim/bosses/false-naga-bite.js';
import { hurtBox, swingBox } from '../../../src/sim/combat/boxes.js';
import { runTicks } from '../../support/test-game.js';
import { PLACE, across, itIsUp, playMove } from '../../support/false-naga-game.js';

const { falseNagaBite, falseNagaPeck, overheats } = ENEMY_MOVES;
const BITES = BOSS_KITS.falseNaga.close.moves;
const HERO_HALF = 10;
// its skull is no longer than this
const SKULL = 34;

// the bite it takes for a hero who stands at `hero`, up to the tick its teeth meet
const bitten = ({ hero, at = 'middle', step = 0 }) => {
  const { game, boss } = itIsUp({ at, hero });
  const { player } = game;
  const { hp } = player;
  const id = biteFor(game, boss, BITES);
  playMove(game, boss, id, ENEMY_MOVES[id].startup - 6);
  player.x += step;
  const hpAsHeSteps = player.hp;
  runTicks(game, 6);
  const early = player.hp < hpAsHeSteps;
  const ahead = (player.x - boss.x) * boss.facing;
  runTicks(game, 6);

  return { id, early, ahead, isHurt: player.hp < hp };
};

const steamOf = ({ summons }) => summons.filter(({ sprite }) => sprite === 'falseNagaJet');

describe('its bite', () => {
  it('is heard and seen to wind back for more than half a second before it lands', () => {
    const { game, boss, heard } = itIsUp({ at: 'middle', hero: 160 });
    const { hp } = game.player;
    heard.length = 0;
    playMove(game, boss, 'falseNagaBite', falseNagaBite.startup - 1);

    expect(falseNagaBite.startup).toBeGreaterThanOrEqual(36);
    expect(heard).toContain('falseNagaCoils');
    expect(falseNagaBite.snaps).toBe(falseNagaBite.startup);
    expect(game.player.hp).toBe(hp);
    runTicks(game, 4);
    expect(heard).toContain('falseNagaSnaps');
  });

  it('takes a hero before it at chest height, and misses one who has stepped back', () => {
    expect(bitten({ hero: 137 + 45 }).isHurt).toBe(true);
    expect(bitten({ hero: 137 + 70 - HERO_HALF, step: 60 }).isHurt).toBe(false);
  });

  // the first of these stand under its throat as it winds back
  it.each([
    ['middle', [92, 104, 116, 124, 150, 162, 176]],
    ['left', [74, 84, 96, 110, 124]],
    ['right', [148, 160, 172, 186, 198]],
  ])('meets the hero with its teeth however near he stands at its %s place', (at, heroes) => {
    for (const hero of heroes) {
      const { id, early, ahead, isHurt } = bitten({ at, hero });
      const { teeth } = ENEMY_MOVES[id];

      expect([early, isHurt], `${id} at ${hero}`).toEqual([false, true]);
      expect(ahead, `${id} at ${hero}`).toBeGreaterThan(teeth - SKULL / 2 - HERO_HALF);
      expect(ahead, `${id} at ${hero}`).toBeLessThan(teeth + SKULL / 2 + HERO_HALF);
    }
  });

  it('comes down from over a hero who stands too close to stretch out at', () => {
    expect([112, 60].map((hero) => bitten({ hero }).id)).toEqual([
      'falseNagaPeck',
      'falseNagaBite',
    ]);
    expect(falseNagaPeck.teeth).toBeLessThan(falseNagaBite.teeth);
  });

  it('turns into the short one for a hero who steps in under its throat as it winds back', () => {
    const { game, boss } = itIsUp({ at: 'middle', hero: 190 });
    playMove(game, boss, 'falseNagaBite', 30);
    game.player.x = boss.x + 44;
    runTicks(game, falseNagaBite.startup - 30);
    const ahead = (game.player.x - boss.x) * boss.facing;

    expect(boss.move.id).toBe('falseNagaPeck');
    expect(Math.abs(ahead - falseNagaPeck.teeth)).toBeLessThan(SKULL / 2);
    runTicks(game, 6);
    expect(game.player.state).toBe('hurt');
  });

  it('reaches as far as its jaws are drawn, and no further', () => {
    const { game, boss } = itIsUp({ at: 'middle', hero: 160 });
    playMove(game, boss, 'falseNagaBite', falseNagaBite.startup + 1);
    const { x, width } = swingBox(boss);
    const reach = x + width - boss.x;

    expect(reach - FALSE_NAGA_POINTS.bite.ahead).toBeLessThanOrEqual(6);
    expect(reach - FALSE_NAGA_POINTS.bite.ahead).toBeGreaterThan(-20);
    expect(x - boss.x).toBeGreaterThan(falseNagaBite.teeth - SKULL);
  });

  it('leaves its neck out over the stones, where it can be struck, until it draws it back', () => {
    const { game, boss } = itIsUp({ at: 'middle', hero: 190 });
    game.player.invincible = 9999;
    const rightOf = () => hurtBox(boss).x + hurtBox(boss).width - boss.x;
    const [from, until] = falseNagaBite.reachesOut;
    const standing = rightOf();
    playMove(game, boss, 'falseNagaBite', from + 2);
    const out = rightOf();
    runTicks(game, until - from);

    expect(out).toBeGreaterThan(standing + 40);
    expect(rightOf()).toBe(standing);
  });
});

describe('its rest on the stones', () => {
  it('lays its neck and its head where a hero can strike them, from the coil to the jaw', () => {
    for (const at of Object.keys(PLACE)) {
      const { game, boss } = itIsUp({ at, hero: 100 });
      playMove(game, boss, 'overheats', 30);
      const { x, width } = hurtBox(boss);
      const { ahead } = FALSE_NAGA_POINTS.headAtRest;
      const head = boss.x + boss.facing * ahead;

      expect(head, at).toBeGreaterThan(across(0));
      expect(head, at).toBeLessThan(across(200));
      expect(head, at).toBeGreaterThanOrEqual(x);
      expect(head, at).toBeLessThanOrEqual(x + width);
    }
  });

  it('blows off its steam from one vent after another, and has done before it lifts its head', () => {
    const { game, boss, heard } = itIsUp({ at: 'middle', hero: 60 });
    game.player.invincible = 9999;
    const steam = new Set();
    let last = 0;
    heard.length = 0;
    playMove(game, boss, 'overheats', 1);
    for (let i = 0; i < overheats.active; i++) {
      const before = steam.size;
      game.summons
        .filter(({ sprite }) => sprite === 'falseNagaSteam')
        .forEach((wisp) => steam.add(wisp));
      last = steam.size > before ? boss.moveTime : last;
      runTicks(game, 1);
    }

    expect(new Set([...steam].map(({ x, y }) => `${Math.round(x)} ${Math.round(y)}`)).size).toBe(
      FALSE_NAGA_POINTS.vents.length,
    );
    expect(heard.filter((key) => key === 'falseNagaOverheats')).toHaveLength(1);
    expect(heard).toContain('falseNagaSteam');
    expect(overheats.active - last).toBeGreaterThan(15);
  });

  it('blows its vents flat to both sides, low over the stones, and is clear of it again soon', () => {
    const { game, boss } = itIsUp({ at: 'middle', hero: 60 });
    playMove(game, boss, 'ventsBlow', 1);
    for (let i = 0; i < 90 && !steamOf(game).length; i++) {
      runTicks(game, 1);
    }

    const jets = steamOf(game);
    expect(jets.map(({ direction }) => direction)).toEqual([-1, 1]);
    expect(jets.every(({ x, direction }) => (x - boss.x) * direction > 0)).toBe(true);
    expect(jets.every(({ y }) => y > boss.y - 14 && y < boss.y)).toBe(true);
    runTicks(game, 20);
    expect(steamOf(game)).toEqual([]);
  });
});
