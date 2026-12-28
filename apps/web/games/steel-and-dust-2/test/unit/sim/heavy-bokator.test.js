import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { BOKATOR_HEAVY_FEEL } from '../../../src/data/heavy-feel/bokator.js';
import { fxLength } from '../../../src/data/fx-sprites.js';
import { activeEnd, moveLength } from '../../../src/data/moves/define-move.js';
import { heroMoves } from '../../../src/data/styles/index.js';
import { BOKATOR_HEAVY_RENDER } from '../../../src/render/fx/heavy/bokator.js';
import { BOKATOR_HEAVY_KIT as KIT } from '../../../src/sim/fx/heavy/bokator.js';
import { FLAME_HOLD, flameTick } from '../../../src/sim/fx/heavy/bokator-bursts.js';
import { breathIn, shedLeaf } from '../../../src/sim/fx/heavy/bokator-particles.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { buildTerrain } from '../../support/terrain-game.js';

const terrain = buildTerrain();
const FLOOR = groundAt(terrain, 100);
const FISTS = heroMoves('bokator', 'fists');
const originalRandom = Math.random;

function hero(overrides = {}) {
  return { x: 100, y: FLOOR, facing: 1, airborne: false, trail: [], ...overrides };
}

const freshGame = (fxSeed) => ({ particles: [], effects: [], summons: [], fxSeed });
const bursts = (game, sprite) =>
  game.summons.filter((summon) => summon.kind === 'burst' && summon.sprite === sprite);
const burning = (game, sprite) =>
  bursts(game, sprite).filter((burst) => burst.time < fxLength(sprite));

// moves the kit's own kinds as update-effects.js does, and plays the bursts as update-summons.js
// does; the shared motes and sparks only age
function age(game) {
  for (const particle of game.particles) {
    particle.life--;
    KIT.particles[particle.kind]?.(particle, terrain);
  }

  game.particles = game.particles.filter((particle) => particle.life > 0);
  game.summons.forEach((burst) => burst.time++);
  game.summons = game.summons.filter((burst) => burst.time < fxLength(burst.sprite));
}

// one tick of a move's dressing, as sim/fx/heavy-feel.js runs it
function dressTick(game, { fighter, move, time }) {
  if (time === 0) {
    KIT.windup(game, fighter, move);
  }

  if (time < move.startup) {
    KIT.gather(game, fighter, move, time);
  }

  if (time === move.startup) {
    KIT.release(game, fighter, move);
  }

  if (time >= move.startup && time < activeEnd(move)) {
    KIT.trail(game, fighter, move, time);
  }
}

const blow = (fighter, move) => ({ attacker: fighter, target: {}, move, x: 120, y: FLOOR - 20 });

// plays a move's dressing tick by tick, landing a blow on `hits`; the most particles alive at once
function playMove(game, { fighter, move, hits = [], ticks = moveLength(move) }) {
  let most = 0;
  for (let time = 0; time < ticks; time++) {
    dressTick(game, { fighter, move, time });
    if (hits.includes(time)) {
      KIT.impact(game, blow(fighter, move));
    }

    age(game);
    most = Math.max(most, game.particles.length);
  }

  return most;
}

function windUp(game, fighter, move) {
  for (let time = 0; time < move.startup; time++) {
    dressTick(game, { fighter, move, time });
  }
}

function recordingPainter() {
  const painter = { rects: [], color: null };
  painter.use = (color) => Object.assign(painter, { color });
  painter.alpha = () => painter;
  painter.rect = (x, y) => {
    painter.rects.push({ x, y, color: painter.color });

    return painter;
  };
  painter.line = () => painter;

  return painter;
}

describe("the Bokator's heavy", () => {
  beforeEach(() => {
    Math.random = () => {
      throw new Error('the Bokator heavy used Math.random');
    };
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('draws golden breath in, each mote reaching his chest as it fades', () => {
    const game = freshGame(7);
    breathIn(game, { x: 100, y: 80 }, { count: 2, spin: 0.13 });
    const motes = [...game.particles];
    for (let i = 0; i < 8; i++) {
      age(game);
    }

    for (const mote of motes) {
      expect(Math.hypot(mote.x - 100, mote.y - 80)).toBeLessThan(3);
    }
  });

  it('lets gold leaf flutter down and come to rest on the ground, not sink through it', () => {
    const game = freshGame(3);
    shedLeaf(game, { x: 100, y: FLOOR - 6 }, { count: 4, lift: 0.4, direction: 1 });
    for (let i = 0; i < 15; i++) {
      age(game);
    }

    for (const leaf of game.particles) {
      expect(leaf.y).toBeLessThanOrEqual(FLOOR);
    }
  });

  it('kicks bronze dust off his planted feet, but not in the air', () => {
    const grounded = freshGame(1);
    const flying = freshGame(1);
    KIT.release(grounded, hero(), FISTS.K1);
    KIT.release(flying, hero({ airborne: true }), FISTS.AK);
    const dust = (game) => game.particles.filter((particle) => particle.kind === 'bokatorDust');
    expect(dust(grounded).length).toBeGreaterThan(0);
    expect(dust(flying)).toEqual([]);
  });

  it('keeps a whole K K K chain within its share of the particles', () => {
    const game = freshGame(11);
    const fighter = hero();
    const k2 = FISTS.K2;
    const spinHits = [0, 3, 6, 9, 12].map((step) => k2.startup + step);
    const most = Math.max(
      playMove(game, { fighter, move: FISTS.K1, hits: [FISTS.K1.startup + 1], ticks: 22 }),
      playMove(game, { fighter, move: k2, hits: spinHits, ticks: 34 }),
      playMove(game, { fighter, move: FISTS.K3, hits: [FISTS.K3.startup + 2] }),
    );
    expect(most).toBeLessThanOrEqual(60);
  });

  // the owner found the hand-drawn lion face behind him wrong; his ultimate's own strips dress it
  it('draws no face behind him: a charged blow has the gold flame of his ultimate instead', () => {
    const game = freshGame(2);
    windUp(game, hero(), FISTS.C1);
    const [flame] = bursts(game, 'gather');
    expect(BOKATOR_HEAVY_RENDER.under).toBeNull();
    expect(bursts(game, 'gather')).toHaveLength(1);
    expect(flame).toMatchObject({ behind: true, y: FLOOR, direction: 1 });
    expect(flame.x).toBeLessThan(100);
  });

  it('lights the flame for a charged blow alone, taller for the longer charge, and never in the air', () => {
    const flameOf = (move, fighter = hero()) => {
      const game = freshGame(4);
      windUp(game, fighter, move);

      return bursts(game, 'gather')[0];
    };
    expect(flameOf(FISTS.K1)).toBeUndefined();
    expect(flameOf(FISTS.C1, hero({ airborne: true, y: FLOOR - 30 }))).toBeUndefined();
    expect(flameOf(FISTS.C2).scale).toBeGreaterThan(flameOf(FISTS.C1).scale);
  });

  it('lights the flame so it burns fullest as he strikes, however short the wind-up', () => {
    const slow = { ...FISTS.C1, startup: 40 };
    expect(slow.startup - flameTick(slow)).toBe(fxLength('gather') / 2);
    expect(flameTick({ ...FISTS.C1, startup: 2 })).toBe(0);
  });

  it('spends the flame into the blow that lands, breaking it into gold leaf', () => {
    const game = freshGame(8);
    const fighter = hero();
    windUp(game, fighter, FISTS.C1);
    const leaves = game.particles.filter((particle) => particle.kind === 'bokatorLeaf').length;
    KIT.impact(game, blow(fighter, FISTS.C1));
    const after = game.particles.filter((particle) => particle.kind === 'bokatorLeaf').length;
    expect(burning(game, 'gather')).toEqual([]);
    expect(after).toBeGreaterThan(leaves);
  });

  it('spends the flame all the same a few ticks after a strike that lands nothing', () => {
    const game = freshGame(9);
    const fighter = hero();
    const move = FISTS.C2;
    windUp(game, fighter, move);
    for (let time = move.startup; time < move.startup + FLAME_HOLD; time++) {
      dressTick(game, { fighter, move, time });
    }

    expect(burning(game, 'gather')).toHaveLength(1);
    dressTick(game, { fighter, move, time: move.startup + FLAME_HOLD });
    expect(burning(game, 'gather')).toEqual([]);
  });

  it('leaves the blow to its painted burst, with a few sparks and no more, fewer from a spin', () => {
    const single = freshGame(10);
    const spin = freshGame(10);
    KIT.impact(single, blow(hero(), FISTS.K1));
    KIT.impact(spin, blow(hero(), FISTS.K2));
    expect(single.summons).toEqual([]);
    expect(spin.particles.length).toBeLessThan(single.particles.length);
    expect(single.particles.length).toBeLessThan(10);
  });

  it('draws every kind of its own without Math.random', () => {
    const game = freshGame(5);
    const move = FISTS.C1;
    playMove(game, { fighter: hero(), move, hits: [move.startup], ticks: move.startup + 1 });
    const painter = recordingPainter();
    for (const particle of game.particles) {
      BOKATOR_HEAVY_RENDER.particles[particle.kind]?.(painter, particle);
    }

    expect(painter.rects.length).toBeGreaterThan(10);
  });

  it('drives a roundhouse through harder than a launcher, which stays under its raider', () => {
    const { moves, lunge } = BOKATOR_HEAVY_FEEL;
    expect(moves.K1.lunge).toBeGreaterThan(lunge);
    expect(moves.UK.lunge).toBeLessThan(lunge);
  });
});
