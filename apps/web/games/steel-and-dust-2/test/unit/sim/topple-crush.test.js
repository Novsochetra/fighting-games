import { afterEach, describe, expect, it } from 'vitest';
import { FX_SPRITES } from '../../../src/data/fx-sprites.js';
import { TOPPLE_HIT } from '../../../src/data/topples.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { movesetOf } from '../../../src/sim/fighters/loadout.js';
import { knockAllShores, updateTopples } from '../../../src/sim/hazards/topples.js';
import { spawnRaiderAt } from '../../../src/sim/stage/spawn-enemy.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { FALL_TICKS, TOWER, toppleGame } from '../../support/topple-game.js';

let road = null;

function fallenOn(kinds, zone) {
  road = toppleGame(zone);
  const { game, topple, at } = road;
  const targets = kinds.map(([kind, offset, y]) =>
    spawnRaiderAt(game, kind, { x: at(offset), y: y ?? groundAt(game.terrain, at(offset)) }),
  );
  knockAllShores(game, topple);
  for (let i = 0; i < FALL_TICKS; i++) {
    updateTopples(game);
  }

  return { ...road, targets };
}

afterEach(() => road.restore());

describe('whoever is under it as it lands', () => {
  it('is out, the biggest raider and the one behind his shield too, for the hero to score', () => {
    const { game, targets } = fallenOn([
      ['juggernaut', 440],
      ['shield', 480],
    ]);

    expect(targets.map(({ state }) => state)).toEqual(['ko', 'ko']);
    expect(game.score).toBeGreaterThan(0);
    expect(game.combo.count).toBe(2);
    expect(game.slowMotion).toBeGreaterThan(0);
  });

  it('is nobody on the banks, nor a raider still walking in', () => {
    const { game, topple, at } = (road = toppleGame());
    const onRim = spawnRaiderAt(game, 'grunt', { x: at(380), y: 184 - TOWER.top });
    const walking = spawnRaiderAt(game, 'grunt', {
      x: at(460),
      y: groundAt(game.terrain, at(460)),
    });
    walking.entering = true;
    game.player.x = at(300);
    knockAllShores(game, topple);
    for (let i = 0; i < FALL_TICKS; i++) {
      updateTopples(game);
    }

    expect([onRim.hp, walking.hp]).toEqual([onRim.maxHp, walking.maxHp]);
    expect(game.player.hp).toBe(game.player.maxHp);
  });

  it('is a hero too, who only takes a knock, and both of them in a run for two', () => {
    road = toppleGame({ coop: true });
    const { game, topple, at } = road;
    const heroes = [game.player, game.partner];
    heroes.forEach((hero, i) => {
      Object.assign(hero, {
        x: at(440 + i * 20),
        y: groundAt(game.terrain, at(440)),
        airborne: false,
      });
    });
    knockAllShores(game, topple);
    for (let i = 0; i < FALL_TICKS; i++) {
      updateTopples(game);
    }

    for (const hero of heroes) {
      expect(hero.maxHp - hero.hp).toBeGreaterThan(0);
      expect(hero.maxHp - hero.hp).toBeLessThanOrEqual(TOPPLE_HIT.hero.damage);
      expect(hero.state).not.toBe('ko');
    }
  });

  it('is a boss who takes a wound of his own size and lives', () => {
    const { targets } = fallenOn([['brute', 460]]);
    const [boss] = targets;

    expect(boss.maxHp - boss.hp).toBeGreaterThan(0);
    expect(boss.maxHp - boss.hp).toBeLessThanOrEqual(TOPPLE_HIT.boss.damage);
    expect(boss.state).not.toBe('ko');
  });

  it('is a guardian lion, held under the pier while awake, untouched while he is stone', () => {
    road = toppleGame();
    const { game, topple, at } = road;
    const lionAt = (offset) =>
      spawnRaiderAt(game, 'singha', { x: at(offset), y: groundAt(game.terrain, at(offset)) });
    const [awake, stone] = [lionAt(440), lionAt(480)];
    startMove(game, stone, 'lionAsleep');
    knockAllShores(game, topple);
    for (let i = 0; i < FALL_TICKS; i++) {
      updateTopples(game);
    }

    expect(awake.move).toBe(movesetOf(game, awake)[awake.def.crushed]);
    expect(awake.hp).toBeLessThan(awake.maxHp);
    expect(awake.crushedAt).toBe(topple.landedAt);
    expect(stone.hp).toBe(stone.maxHp);
    expect(stone.move).toBe(movesetOf(game, stone).lionAsleep);
    expect(stone.crushedAt).toBeUndefined();
  });

  it('is seen under the blow: no flat flash held over him, his wound shown over his head', () => {
    const { game, targets } = fallenOn([['singha', 440]]);
    const [lion] = targets;
    const [wound] = game.floaters.filter(({ text }) => /^\d+$/.test(text));

    expect([lion.flashTime, lion.armorFlash]).toEqual([0, 0]);
    expect(wound.y).toBeLessThan(lion.y - lion.def.hurtShape[1] * lion.scale);
  });
});

describe('what it throws up', () => {
  it('is dust along all of it, brick, leaves, a shake and the birds', () => {
    const { game, at } = fallenOn([]);
    const cloudsOf = (name) => game.summons.filter(({ sprite }) => sprite === name);

    for (const name of ['toppleDust', 'toppleRoll']) {
      const places = cloudsOf(name).map(({ x }) => x);
      expect(Math.min(...places), name).toBeLessThan(at(TOWER.at + 40));
      expect(Math.max(...places), name).toBeGreaterThan(at(TOWER.at + TOWER.length - 40));
    }

    expect(game.summons.some(({ sprite }) => sprite === 'toppleDoves')).toBe(true);
    expect(game.particles.some(({ kind }) => kind === 'lump')).toBe(true);
    expect(game.particles.some(({ kind }) => kind === 'leaf')).toBe(true);
    expect(game.camera.shakeAmount).toBeGreaterThan(0);
  });

  it('is up over all it hides on the very tick it lands', () => {
    const { game, at } = fallenOn([]);
    const seen = game.summons.filter(({ sprite, time }) => sprite === 'toppleDust' && time > 0);
    const places = seen.map(({ x }) => x);

    expect(Math.min(...places)).toBeLessThan(at(TOWER.at + 40));
    expect(Math.max(...places)).toBeGreaterThan(at(TOWER.at + TOWER.length - 40));
  });

  it('never hides a fighter: the tall clouds rise behind them, only a low roll in front', () => {
    const { game } = fallenOn([]);
    const inFront = game.summons.filter(
      ({ sprite, behind }) => /Dust|Roll/.test(sprite) && !behind,
    );

    expect(new Set(inFront.map(({ sprite }) => sprite))).toEqual(new Set(['toppleRoll']));
    expect(FX_SPRITES.toppleRoll.frameHeight).toBeLessThan(FX_SPRITES.toppleDust.frameHeight / 2);
  });

  it('is water where it falls across a pool, no two splashes alike side by side', () => {
    const { game, sounds } = fallenOn([], {
      moats: [[416, 544, 'pool']],
      topples: [{ ...TOWER, shores: [{ at: 380 }, { at: 404 }] }],
    });

    // the old city's own green water, not the blue of the other roads' moats
    const splashes = game.summons.filter(({ sprite }) => sprite === 'spSplash');

    expect(splashes.length).toBeGreaterThan(1);

    splashes.slice(1).forEach((splash, i) => {
      expect(splash.direction).not.toBe(splashes[i].direction);
    });

    expect(splashes.every(({ time }) => time > 0)).toBe(true);
    expect(sounds).toContain('splash');
  });
});
