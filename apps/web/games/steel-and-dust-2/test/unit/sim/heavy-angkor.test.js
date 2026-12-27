import { describe, expect, it } from 'vitest';
import { ANGKOR_HEAVY_ART as ART } from '../../../src/art/heavy-fx/angkor.js';
import { buildChain } from '../../../src/audio/context/build-chain.js';
import { ANGKOR_HEAVY_SOUNDS } from '../../../src/audio/live/heavy/angkor.js';
import { ANGKOR_HEAVY_FEEL as FEEL } from '../../../src/data/heavy-feel/angkor.js';
import { ANGKOR_HEAVY_KIT as KIT } from '../../../src/sim/fx/heavy/angkor.js';
import { createPlayingGame } from '../../support/test-game.js';
import { createFakeAudioContext, nodesOfKind } from '../audio/fake-audio-context.js';

describe("the Angkor Warrior's heavy", () => {
  it('adds only a few pale sparks where it lands, as his arcs are in his strips', () => {
    const game = createPlayingGame({ settings: { hero: 'angkor' } });
    game.particles.length = 0;
    KIT.release(game, game.player, {});
    KIT.trail(game, game.player, {});
    expect(game.particles).toEqual([]);
    KIT.impact(game, { x: 40, y: 90 });
    expect(game.particles).toHaveLength(4);
    expect(game.particles.some(({ color }) => color === ART.hot)).toBe(true);
  });

  it('steps in firmly, and less on the launchers and the great split', () => {
    expect(FEEL.lunge).toBeLessThanOrEqual(2);
    Object.values(FEEL.moves).forEach(({ lunge }) => expect(lunge).toBeLessThan(FEEL.lunge));
  });

  it('rings its charge out within half a second, no louder than the game charges', () => {
    const context = createFakeAudioContext({ state: 'running' });
    const live = { context, chain: buildChain(context) };
    context.nodes.length = 0;
    ANGKOR_HEAVY_SOUNDS.heavyAngkorCharge(live, 2);
    for (const gain of nodesOfKind(context, 'gain')) {
      const { events } = gain.gain;
      const [, peak] = events.find(([kind]) => kind === 'linearRampToValueAtTime');
      const [, , end] = events.find(([kind]) => kind === 'exponentialRampToValueAtTime');
      expect(peak).toBeLessThanOrEqual(0.1);
      expect(end).toBeLessThanOrEqual(2.5);
    }
  });
});
