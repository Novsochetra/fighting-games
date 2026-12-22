import { describe, expect, it } from 'vitest';
import { knockOut } from '../../../src/sim/combat/knock-out.js';
import { enemySpriteFrame } from '../../../src/sim/enemy-animation.js';
import { standOff } from '../../support/lion-terrace.js';
import { runTicks } from '../../support/test-game.js';

// each climbed onto its plinth in its standing pose, four square paws on thin air
describe('a beaten lion going up onto its plinth', () => {
  it('is drawn leaping all the way up', () => {
    const { game, lead, twin } = standOff();
    knockOut(game, lead, 1);

    const inAir = [];
    for (let tick = 0; tick < 700; tick++) {
      runTicks(game, 1);
      const leaping = [lead, twin].filter(({ resting }) => resting.step === 'hop');
      inAir.push(...leaping.map((lion) => enemySpriteFrame(lion)[0]));
    }

    expect(inAir.length).toBeGreaterThan(20);
    expect(new Set(inAir)).toEqual(new Set(['pounce']));
    expect([lead, twin].map(({ resting }) => resting.step)).toEqual(['sit', 'sit']);
  });
});
