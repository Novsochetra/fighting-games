export const picture = (name, width = 10, height = 8) => ({
  ready: true,
  image: { name, width, height },
});
export const TILES = {
  dress: {
    tuft: Object.assign(picture('tuft-0'), {
      frames: [picture('tuft-0'), picture('tuft-1'), picture('tuft-2')],
    }),
    bird: Object.assign(picture('bird-0'), { frames: [picture('bird-0'), picture('bird-1')] }),
  },
};
export const TELL = { sprite: 'tuft', period: 120, glintRange: 100, flush: 'bird', flushRise: 0.6 };

export function recorder() {
  const drawn = [];
  const rects = [];
  const painter = {
    context: {
      drawImage: (image, x, y) => drawn.push([image.name, x, y]),
      fillRect: () => {},
      save: () => {},
      restore: () => {},
      translate: () => {},
      scale: () => {},
    },

    use(color) {
      this.color = color;

      return this;
    },

    rect(x, y, width, height) {
      rects.push([this.color, x, y, width, height]);

      return this;
    },
  };

  return { painter, drawn, rects };
}

// a cover at x 240 whose tell blinks its glints at tick 0 (240 is a whole number of blinks)
export function gameWith(cover, { tick = 0, heroX = 40 } = {}) {
  return {
    tickCount: tick,
    player: { x: heroX, state: 'idle' },
    partner: null,
    covers: [{ x: 240, y: 184, halfWidth: 20, height: 40, hider: null, flushed: null, ...cover }],
  };
}
