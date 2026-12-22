import { beforeEach, describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { isConvoy } from '../../../src/sim/hazards/boat-motion.js';
import { holdPost, isPosted, postRaiders } from '../../../src/sim/hazards/posts.js';
import { routeGame, startAt } from '../../support/route-walker.js';

const PHNOM_DA = MISSIONS.find((mission) => mission.theme === 'phnomDa');
const CANAL = PHNOM_DA.zones.findIndex((zone) => zone.scene === 'canal');
const LAKE = PHNOM_DA.terrain.water.find((span) => span.lake);
const PERCH = { kind: 'poler', at: 466, rise: 64 };

describe('a raider posted over the lane', () => {
  let game;
  let ferry;
  let raider;

  beforeEach(() => {
    const route = routeGame('phnomDa', CANAL);
    game = route.game;
    startAt(game, LAKE.from + 50, { onDeck: true });
    ferry = game.boats.find((boat) => isConvoy(boat));
    postRaiders(game, { left: route.zone.left, posted: [PERCH] });
    raider = game.fighters.find(({ post }) => post);
  });

  const ferryAt = (x) => {
    ferry.x = x;
    Object.assign(game.player, { x: x + 60, y: ferry.y, airborne: false });
  };

  it('stays where he is put, turned to the hero, while the ferry is far off', () => {
    ferryAt(raider.x - 300);

    expect(holdPost(game, raider)).toBe(true);
    expect(isPosted(raider)).toBe(true);
    expect(raider).toMatchObject({ y: 120, facing: -1, airborne: false });
  });

  it('leaps toward the deck once it comes by under him', () => {
    ferryAt(raider.x - 90);
    holdPost(game, raider);

    expect(isPosted(raider)).toBe(false);
    expect(raider).toMatchObject({ airborne: true, dropping: true, state: 'air' });
    expect(raider.vy).toBeLessThan(0);
  });

  it('is left to his own brain while the hero is up there with him, and watches on after', () => {
    ferryAt(raider.x - 300);
    Object.assign(game.player, { x: raider.x - 40, y: raider.y });
    expect(holdPost(game, raider)).toBe(false);

    ferryAt(raider.x - 300);
    expect(holdPost(game, raider)).toBe(true);
  });

  it('throws himself after a deck that has left him behind', () => {
    ferryAt(raider.x + 260);
    holdPost(game, raider);

    expect(raider.airborne).toBe(true);
    expect(raider.vx).toBeGreaterThan(2);
  });

  it('leaps again when he comes down on his perch, and fights on once he is off it', () => {
    ferryAt(raider.x - 90);
    holdPost(game, raider);
    Object.assign(raider, { airborne: false, y: 120 });
    holdPost(game, raider);
    expect(isPosted(raider)).toBe(true);

    Object.assign(raider, { state: 'idle' });
    holdPost(game, raider);
    Object.assign(raider, { airborne: false, y: ferry.y });
    holdPost(game, raider);
    expect(raider.post).toBe(null);
    expect(holdPost(game, raider)).toBe(false);
  });

  it('is anybody who gets up on a perch by himself, or the ferry would sail on without him', () => {
    raider.post = null;
    ferryAt(raider.x - 300);
    expect(holdPost(game, raider)).toBe(true);
    expect(isPosted(raider)).toBe(true);

    ferryAt(raider.x + 260);
    holdPost(game, raider);
    expect(raider.airborne).toBe(true);
  });

  it("is off his perch once he is on the ferry's canopy, though that is higher than a low perch", () => {
    ferryAt(raider.x - 90);
    const [canopy] = ferry.roofs;
    const perch = canopy.y + 8;
    raider.y = perch;
    holdPost(game, raider);
    expect(raider.post).toMatchObject({ perch });

    Object.assign(raider, { airborne: false, x: canopy.x + 20, y: canopy.y });
    holdPost(game, raider);
    expect(raider.post).toBe(null);
  });

  it('is not needed over a boat of their own: he drops back onto her instead', () => {
    raider.post = null;
    ferryAt(raider.x + 260);
    ferry.sailing = true;
    game.boats.push({ kind: 'pdRaft', x: raider.x - 40, y: ferry.y, width: 96, raiders: [raider] });

    expect(holdPost(game, raider)).toBe(true);
    expect(raider).toMatchObject({ post: null, airborne: true, y: 121 });
    expect(raider.vx).toBeGreaterThan(0);
  });

  it('is nobody who stands on the ferry herself or on the roof over her', () => {
    ferryAt(raider.x - 60);
    for (const deck of [ferry, ...ferry.roofs]) {
      Object.assign(raider, { post: null, x: deck.x + 20, y: deck.y });

      expect(holdPost(game, raider)).toBe(false);
      expect(raider.post).toBe(null);
    }
  });

  it('is out of the count once he is down', () => {
    raider.state = 'ko';

    expect(isPosted(raider)).toBe(false);
  });
});
