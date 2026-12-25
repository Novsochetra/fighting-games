import { beforeEach, describe, expect, it } from 'vitest';
import { takePicture } from '../../src/photo/take-picture.js';
import { GRAIN } from '../../src/view/grain.js';

const PLAN = { width: 40, height: 20, crop: 2, smoothing: 4 };

let game;
let drawn;

beforeEach(() => {
  drawn = null;
  game = {
    tall: 10,
    lens: 1.5,
    opt: { drawFar: 0.7 },
    cam: { aspect: 1 },
    post: {
      film: null,

      resize(width, height, samples, glow) {
        Object.assign(this, { width, height, samples, glow });
      },
    },

    resize() {
      this.tall = 10;
      this.cam.aspect = 1;
    },

    frame(dt) {
      const { tall, lens, cam, post } = this;
      drawn = { dt, tall, lens, aspect: cam.aspect, grain: GRAIN.value, ...post };
    },

    renderer: {
      async readRenderTargetPixelsAsync(...asked) {
        asked.at(-1).fill(7);
      },
    },
  };
});

describe('taking a picture', () => {
  it('draws the same moment on a film of the size asked for', async () => {
    const pixels = await takePicture(game, PLAN);

    expect(drawn).toMatchObject({ dt: 0, tall: 20, lens: 3, aspect: 2, width: 40, height: 20 });
    expect(drawn.film).toMatchObject({ width: 40, height: 20 });
    expect(pixels).toHaveLength(40 * 20 * 4);
    expect(pixels[0]).toBe(7);
  });

  it('spreads light and stars as wide as the screen does', async () => {
    await takePicture(game, PLAN);

    expect(drawn.glow).toEqual({ w: 10, h: 5 });
    expect(drawn.grain).toBe(4);
  });

  it('puts the screen back, also after a picture that failed', async () => {
    game.frame = () => {
      throw new Error('lost');
    };

    await expect(takePicture(game, PLAN)).rejects.toThrow('lost');
    expect(game).toMatchObject({ tall: 10, lens: 1.5, opt: { drawFar: 0.7 }, cam: { aspect: 1 } });
    expect(game.post.film).toBeNull();
    expect(GRAIN.value).toBe(1);
  });
});
