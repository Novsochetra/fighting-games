import { describe, expect, it } from 'vitest';
import { BOAT, BOAT_KINDS } from '../../../src/data/boats.js';
import {
  deckWay,
  nearestConvoyBoat,
  paceOf,
  ridesBoat,
  sail,
  wayNow,
} from '../../../src/sim/hazards/boat-motion.js';
import { planLeap } from '../../../src/sim/brains/enemy/leap.js';

const deck = (x, width) => ({ x, y: 184, width, phase: 0 });
const standing = (x) => ({ x, y: 184, airborne: false, state: 'idle' });

describe('the boats on a lake', () => {
  it('carry whoever stands on the deck, and leave whoever is in the air', () => {
    const boat = deck(100, 80);
    const rider = standing(120);
    const jumper = { ...standing(130), airborne: true };
    const ashore = standing(60);

    sail({ fighters: [rider, jumper, ashore] }, boat, 2);

    expect([boat.x, rider.x, jumper.x, ashore.x]).toEqual([102, 122, 130, 60]);
    expect(ridesBoat(boat, { ...standing(150), state: 'ult' })).toBe(false);
  });

  it('sail on a swell of their own, never stopping or racing', () => {
    const paces = Array.from({ length: 600 }, (_, tickCount) => paceOf({ tickCount }, deck(0, 80)));

    expect(Math.min(...paces)).toBeGreaterThan(BOAT.speed * 0.8);
    expect(Math.max(...paces)).toBeLessThan(BOAT.speed * 1.2);
  });

  it("come alongside the convoy's deck nearest the hero, never a raider's", () => {
    const near = deck(300, 80);
    const raiders = { ...deck(260, 60), raiders: [] };
    const game = { boats: [deck(0, 80), near, raiders] };

    expect(nearestConvoyBoat(game, 290)).toBe(near);
  });

  it('are passed over while they have not come yet', () => {
    const far = deck(0, 80);
    const unseen = { ...deck(300, 80), absent: true };

    expect(nearestConvoyBoat({ boats: [far, unseen] }, 290)).toBe(far);
    expect(nearestConvoyBoat({ boats: [unseen] }, 290)).toBeNull();
  });
});

describe('a deck on a beast', () => {
  const elephant = (over) => ({ ...deck(100, 104), kind: 'elephant', ...over });

  it('keeps one pace, but for its pool', () => {
    const paces = (boat) =>
      new Set(Array.from({ length: 60 }, (_, tickCount) => paceOf({ tickCount }, boat)));

    expect(paces(elephant())).toEqual(new Set([BOAT_KINDS.elephant.speed]));
    expect(paces(elephant({ wallow: { from: 120, to: 200, speed: 0.4 } }))).toEqual(new Set([0.4]));
    expect(paces(elephant({ wallow: { from: 300, to: 400, speed: 0.4 } }))).toEqual(
      new Set([BOAT_KINDS.elephant.speed]),
    );
  });

  it('steps by whole world pixels, as the screen scrolls, and loses none of its way', () => {
    const boat = elephant();
    const steps = Array.from({ length: 100 }, () => wayNow(boat, 0.6));

    expect(new Set(steps)).toEqual(new Set([0, 1]));
    expect(steps.reduce((sum, step) => sum + step, 0)).toBe(60);
    expect(wayNow(deck(0, 80), 0.6)).toBe(0.6);
  });

  it('tells the screen how far it went, for as long as every hero is over it or a cart beside it', () => {
    const boat = elephant({ moving: true, step: 1 });
    const game = { boats: [boat], player: standing(150) };
    expect(deckWay(game)).toBe(1);

    game.partner = standing(60);
    expect(deckWay(game)).toBe(0);
    game.boats.push({ ...deck(20, 76), target: boat, state: 'docked' });
    expect(deckWay(game)).toBe(1);
    game.boats.pop();
    game.partner.away = true;
    expect(deckWay(game)).toBe(1);

    boat.moving = false;
    expect(deckWay(game)).toBe(0);
    expect(deckWay({ boats: [{ ...deck(100, 80), moving: true }], player: standing(120) })).toBe(0);
  });

  it('takes along whoever jumps over it and the loot in the air, and nobody beside it', () => {
    const jumper = { ...standing(130), y: 150, airborne: true };
    const beside = { ...standing(90), y: 150, airborne: true };
    const fallen = { ...standing(130), y: 200, airborne: true };
    const coin = { x: 140, y: 170 };
    sail({ fighters: [jumper, beside, fallen], loot: [coin] }, elephant(), 2);

    expect([jumper.x, beside.x, fallen.x, coin.x]).toEqual([132, 90, 130, 142]);
  });

  it('leaves whoever stands on a cart over its end to the cart, and the loot that lies there', () => {
    const onCart = { ...standing(110), y: 178 };
    const coin = { x: 108, y: 178, landed: true };
    sail({ fighters: [onCart], loot: [coin] }, elephant(), 2);

    expect([onCart.x, coin.x]).toEqual([110, 108]);
  });
});

describe("a raider's leap on a lake", () => {
  const terrain = {
    heights: new Int16Array(600).fill(330),
    platforms: [deck(100, 80), deck(220, 80)],
    water: [{ from: 0, to: 600, level: 196, lake: true }],
  };
  const raider = (x, facing) => ({ ...standing(x), facing, walkDirection: 1, state: 'walk' });

  it('leaps to the next deck in reach, and walks on along its own', () => {
    expect(planLeap(terrain, raider(176, 1), 400)).toBe(230);
    expect(planLeap(terrain, raider(140, 1), 400)).toBeNull();
  });

  it('never leaps out over open water with no deck in reach', () => {
    expect(planLeap(terrain, raider(296, 1), 600)).toBeNull();
    expect(planLeap(terrain, raider(104, -1), 0)).toBeNull();
  });
});

describe('a boat with a pace of its own', () => {
  it('swells about it as the others do about theirs', () => {
    const paceAt = (kind, tickCount) => paceOf({ tickCount }, { kind, phase: 0 });

    expect(paceAt('pdFerry', 0)).toBe(BOAT_KINDS.pdFerry.speed);
    expect(paceAt('ferry', 0)).toBe(BOAT.speed);
    expect(paceAt('pdFerry', 130)).toBeCloseTo(paceAt('ferry', 130) / BOAT.speed);
  });
});
