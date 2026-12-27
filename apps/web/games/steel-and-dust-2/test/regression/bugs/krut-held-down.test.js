import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { applyHit } from '../../../src/sim/combat/apply-hit.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { isHovering } from '../../../src/sim/fighters/hover.js';
import { krutArena } from '../../support/krut-arena.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const REACH = 40;
const EVERY = 12;
const LAUNCH = { damage: 1, knockback: [1, -4], launch: true, hitstop: 2, hitstun: 10 };

// the hero keeps to him and strikes with a launching blow as often as the light ones come round
function strikeOn({ game, krut }, tick) {
  const { player } = game;
  player.x += Math.sign(krut.x - player.x) * Math.min(1.7, Math.abs(krut.x - player.x));
  if (tick % EVERY === 0 && Math.abs(krut.x - player.x) < REACH) {
    applyHit(game, { attacker: player, target: krut, move: LAUNCH, x: krut.x, y: krut.y - 30 });
  }
}

describe('Krut brought down by a hero who does not let up', () => {
  beforeEach(() => {
    Math.random = seededRandom(3);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  // he rose from his knee into the next blow, and was held on the floor until he was beaten
  it('gets off his knee and away on the wing before the next blow can bring him down', () => {
    const arena = krutArena({ hero: 200, at: 210 });
    const { game, krut } = arena;
    startMove(game, krut, 'krutKneel');
    const states = new Set();
    let ticks = 0;
    for (; ticks < 160 && !(isHovering(krut) && !krut.move); ticks++) {
      strikeOn(arena, ticks);
      runTicks(game, 1);
      states.add(krut.state);
    }

    expect(ticks).toBeLessThan(140);
    expect(states).not.toContain('juggle');
    expect(Math.abs(krut.x - game.player.x)).toBeGreaterThan(REACH);
  });

  it('beats his wing across a hero who strikes him from under it', () => {
    const arena = krutArena({ hero: 200, at: 215 });
    const { game, krut } = arena;
    startMove(game, krut, 'krutBuffet');
    for (let tick = 1; tick < 40; tick++) {
      strikeOn(arena, tick);
      runTicks(game, 1);
    }

    expect(game.player.hp).toBeLessThan(game.player.maxHp);
  });
});
