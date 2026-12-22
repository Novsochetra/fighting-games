import { describe, expect, it } from 'vitest';
import { SURFACE } from '../../../src/data/ambush.js';
import { flushLurkersIn, lieInWait, lurkBy } from '../../../src/sim/hazards/lurkers.js';
import { pendingAmbushes } from '../../../src/sim/stage/ambush.js';
import { createFloodGame } from '../../support/flood-game.js';
import { runTicks } from '../../support/test-game.js';

const lurkers = (game) => game.projectiles.filter((shot) => shot.kind === 'lurker');
const raiders = (game) => game.fighters.filter((fighter) => fighter.side === 'enemy');

function lurking(rise = -8, spots = [330]) {
  const made = createFloodGame(rise);
  made.hero.x = 230;
  made.hero.invincible = 9999;
  const waits = lurkBy(made.game, { kind: 'diver', spots });

  return { ...made, waits, lurker: lurkers(made.game)[0] };
}

describe('a diver waiting under the water', () => {
  it('waits at the free spot nearest to the hero, and there is one diver to a spot', () => {
    const { game, lurker } = lurking(-8, [420, 180, 330]);
    expect(lurker.x).toBe(180);

    lurkBy(game, { kind: 'diver', spots: [420, 180, 330] });
    expect(lurkers(game)[1].x).toBe(330);
    expect(lurkBy(game, { kind: 'diver', spots: [180] })).toBe(false);
  });

  it('finds water by the hero where his wave names no spot', () => {
    const { lurker, hero } = lurking(-8, null);

    expect(Math.abs(lurker.x - hero.x)).toBe(Math.abs(SURFACE.gaps[0]));
  });

  it('has nowhere to wait off the screen, or where there is no water', () => {
    expect(lurking(-8, [900]).waits).toBe(false);
    const { game } = createFloodGame(-8);
    game.terrain.floods = undefined;
    expect(lurkBy(game, { kind: 'diver' })).toBe(false);
  });

  it('counts as one still to come until he is ashore', () => {
    const { game, lurker } = lurking();
    expect(pendingAmbushes(game)).toBe(1);

    runTicks(game, SURFACE.warn + 1);
    expect(lurker.rise).not.toBe(null);
    expect(pendingAmbushes(game) + raiders(game).length).toBe(1);

    runTicks(game, 12);
    expect(pendingAmbushes(game)).toBe(0);
    expect(raiders(game)).toHaveLength(1);
  });

  it('follows the water as it rises', () => {
    const { game, flood, lurker } = lurking();
    Object.assign(flood, { level: 188, target: 188 });
    lieInWait(game, lurker);

    expect(lurker.y).toBe(188);
  });
});

describe('a diver coming up', () => {
  it('is told by a fish half a second before the splash he bursts out in', () => {
    const { game, sounds } = lurking();
    const bursts = () =>
      game.summons.filter(({ kind }) => kind === 'burst').map((one) => one.sprite);

    runTicks(game, SURFACE.warn - SURFACE.fish + 1);
    expect(bursts()).toEqual(['reedFish']);
    expect(sounds.map(({ key }) => key)).toContain('splash');

    runTicks(game, SURFACE.fish);
    expect(bursts()).toContain('siltSplash');
  });

  it('lands on the bank toward the hero, striking, clear of the water', () => {
    const { game } = lurking();
    runTicks(game, SURFACE.warn + 2);
    let struck = false;
    for (let i = 0; i < 60; i++) {
      runTicks(game, 1);
      struck ||= raiders(game)[0]?.move?.id === 'dropSlam';
    }

    const [diver] = raiders(game);
    expect(struck).toBe(true);
    expect(diver.x).toBeLessThan(300);
    expect(diver.y).toBe(184);
    expect(diver.hp).toBe(diver.maxHp);
    expect(lurkers(game)).toEqual([]);
  });

  it('comes up at once, dazed, under a blow that reaches his reed', () => {
    const { game, lurker } = lurking();
    flushLurkersIn(game, { x: 100, y: 150, width: 40, height: 40 });
    expect(lurker.rise).toBe(null);

    flushLurkersIn(game, { x: lurker.x - 4, y: lurker.y - 12, width: 8, height: 8 });
    runTicks(game, 12);
    expect(raiders(game)[0].state).toBe('juggle');
  });

  it('sends one raider, not two, when two blows reach him in a tick and no floor by him is dry', () => {
    const { game, lurker } = lurking();
    game.terrain.floods.forEach((flood) => Object.assign(flood, { level: 0, target: 0 }));
    const blow = { x: lurker.x - 4, y: lurker.y - 12, width: 8, height: 8 };
    flushLurkersIn(game, blow);
    flushLurkersIn(game, blow);
    lieInWait(game, lurker);

    expect(raiders(game)).toHaveLength(1);
  });

  it('walks in instead once the hero has left his spot behind', () => {
    const { game, lurker } = lurking();
    game.camera.x = 500;
    game.player.x = 700;
    lieInWait(game, lurker);

    expect(lurker.dead).toBe(true);
    expect(raiders(game)[0].entering).toBe(true);
  });
});
