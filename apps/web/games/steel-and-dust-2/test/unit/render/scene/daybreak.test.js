import { describe, expect, it } from 'vitest';
import {
  airInShare,
  daybreakAge,
  daybreakLook,
  daybreakShare,
  quenchAir,
  thinnedBy,
} from '../../../../src/render/scene/daybreak.js';

const GLOW = { kind: 'lightSprites', lights: [{ name: 'halo-fire', alpha: 0.8 }] };
const SPARKS = { kind: 'ash', color: 'embers' };
const BIRDS = { kind: 'birds' };
const DAYBREAK = { fade: 100, quench: [GLOW, 'embers'], thin: ['court-smoke'] };

const gameAt = (tickCount, over) => ({ tickCount, lootTime: over ? 1 : 0, clearTime: 0 });

describe('the morning after the last boss falls', () => {
  it('counts from the tick the fight is first seen over, and stops counting if it is not', () => {
    const game = gameAt(500, false);

    expect(daybreakAge(game)).toBe(-1);

    game.lootTime = 1;

    expect(daybreakAge(game)).toBe(0);

    game.tickCount = 560;

    expect(daybreakAge(game)).toBe(60);

    game.lootTime = 0;

    expect(daybreakAge(game)).toBe(-1);
  });

  it('comes in over its fade, and never on a scene that asks for none', () => {
    const game = gameAt(100, true);

    daybreakShare(game, DAYBREAK);
    game.tickCount = 150;

    expect(daybreakShare(game, DAYBREAK)).toBe(0.5);
    expect(daybreakShare(game, null)).toBe(0);

    game.tickCount = 400;

    expect(daybreakShare(game, DAYBREAK)).toBe(1);
  });

  it("fades the fires' light, stops their sparks half way and leaves the rest of the air", () => {
    const early = quenchAir([GLOW, SPARKS, BIRDS], { daybreak: DAYBREAK, share: 0.25 });
    const late = quenchAir([GLOW, SPARKS, BIRDS], { daybreak: DAYBREAK, share: 0.75 });

    expect(early[0].lights[0].alpha).toBeCloseTo(0.6);
    expect(early.slice(1)).toEqual([SPARKS, BIRDS]);
    expect(late[0].lights[0].alpha).toBeCloseTo(0.2);
    expect(late.slice(1)).toEqual([BIRDS]);
  });

  it('leaves the air alone before the fight is over', () => {
    const air = [GLOW, SPARKS];

    expect(quenchAir(air, { daybreak: DAYBREAK, share: 0 })).toBe(air);
  });

  it('thins only the layers it names, to a fifth', () => {
    expect(thinnedBy(DAYBREAK, { name: 'court-smoke' }, 1)).toBeCloseTo(0.2);
    expect(thinnedBy(DAYBREAK, { name: 'court-towers' }, 1)).toBe(1);
  });

  it('tells the ground what it puts out and with what picture, once a scene has a morning', () => {
    const douse = { pieces: ['basket'], out: 'basket-out', stagger: 45 };
    const zoneScenes = { byName: { court: { daybreak: { douse } }, moat: {} } };
    const dress = { 'basket-out': { ready: true } };
    const game = gameAt(10, false);

    expect(daybreakLook(game, { zoneScenes, dress })).toEqual({
      age: -1,
      ...douse,
      out: dress['basket-out'],
    });
    expect(daybreakLook(game, { zoneScenes: { byName: { moat: {} } }, dress })).toBeNull();
  });

  it('lets its own air in over its ticks, or at once where it names none', () => {
    const game = { ...gameAt(500, true), daybreakAt: undefined };
    daybreakAge(game);
    game.tickCount = 530;

    expect(airInShare(game, { airIn: 60 })).toBeCloseTo(0.5);
    expect(airInShare(game, DAYBREAK)).toBe(1);
  });

  it('takes away whole what the new sky has no more of', () => {
    const clearing = { ...DAYBREAK, clears: ['court/streamers-high'] };

    expect(thinnedBy(clearing, { name: 'court/streamers-high' }, 0.25)).toBe(0.75);
    expect(thinnedBy(clearing, { name: 'court/streamers-high' }, 1)).toBe(0);
    expect(thinnedBy(DAYBREAK, { name: 'court/streamers-high' }, 1)).toBe(1);
  });
});
