import { describe, expect, it } from 'vitest';
import { drawGlowSteps, steppersIn } from '../../../../src/render/scene/ambient/glow-steps.js';

const EFFECT = { spans: [[0, 200]], frames: ['step-0', 'step-1'] };
const fighter = (x, state, airborne = false) => ({ x, y: 184, state, airborne });
const gameWith = (fighters) => ({ fighters, camera: { x: 1000 } });
// the zone's left wall at 900, so the camera is 100 into it
const AIR = { cameraX: 100 };

describe('steps that light the wet ground', () => {
  it('glow under those walking or running on the wet stretch alone', () => {
    const game = gameWith([
      fighter(950, 'walk'),
      fighter(960, 'run'),
      fighter(970, 'idle'),
      fighter(980, 'run', true),
      fighter(1150, 'walk'),
    ]);

    expect(steppersIn(EFFECT, { game, ...AIR }).map(({ x }) => x)).toEqual([950, 960]);
  });

  it('lay a frame of the ring at each one’s feet, on the screen', () => {
    const drawn = [];
    const context = {
      save: () => {},
      restore: () => {},
      drawImage: (...args) => drawn.push(args),
    };
    const sprites = { 'step-0': { ready: true, image: { width: 22, height: 8 } } };
    const game = gameWith([fighter(950, 'walk')]);

    drawGlowSteps({ context }, { effect: EFFECT, tick: 0, ...AIR, sprites, game });

    expect(drawn).toHaveLength(1);
    expect(drawn[0].slice(5, 7)).toEqual([950 - 1000 - 11, 180]);
  });

  it('draw nothing on the title, with no fight to read', () => {
    expect(() => drawGlowSteps({}, { effect: EFFECT, tick: 0, cameraX: 0 })).not.toThrow();
  });
});
