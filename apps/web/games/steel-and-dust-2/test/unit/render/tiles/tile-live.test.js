import { describe, expect, it } from 'vitest';
import { tileHash } from '../../../../src/render/tiles/tile-cells.js';
import { drawLive } from '../../../../src/render/tiles/tile-live.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const image = (name) => ({ recordingId: () => name });
const oxen = {
  art: {
    image: image('grazing'),
    awake: { ready: true, image: image('heads-up') },
    wakes: 'flush',
    frames: [],
  },
  left: 10,
  top: 20,
};

function drawnWith(look) {
  const { context, log } = createRecordingContext(null);
  drawLive(context, { live: [oxen], look: { tick: 0, ...look } });

  return log.find((call) => call.startsWith('drawImage('));
}

describe('a beast that wakes as a raider bursts out of cover', () => {
  it('grazes until a raider is flushed, whatever the boss does', () => {
    expect(drawnWith({ bossAwake: true, startled: false })).toBe('drawImage(grazing,10,20)');
    expect(drawnWith({ bossAwake: false, startled: true })).toBe('drawImage(heads-up,10,20)');
  });
});

describe('a cover that throws off its loose part as its raider leaps', () => {
  const hut = {
    art: {
      image: Object.assign(image('hut'), { width: 64 }),
      awake: { ready: true, image: image('hut-bare') },
      wakes: 'sprung',
      frames: [],
    },
    left: 100,
    top: 20,
  };

  function shown(sprungAt) {
    const { context, log } = createRecordingContext(null);
    drawLive(context, { live: [hut], look: { tick: 0, bossAwake: true, sprungAt } });

    return log.find((call) => call.startsWith('drawImage('));
  }

  it('stands without it once a cover inside its width has leapt, and with it before', () => {
    expect(shown([])).toBe('drawImage(hut,100,20)');
    expect(shown([90, 170])).toBe('drawImage(hut,100,20)');
    expect(shown([132])).toBe('drawImage(hut-bare,100,20)');
  });
});

describe('birds that burst out of the crowns as a raider bursts out of cover', () => {
  const frame = (name) => ({ ready: true, image: { recordingId: () => name } });
  const flock = {
    art: {
      image: frame('perched').image,
      frames: [frame('wings-up'), frame('wings-down')],
      period: 4,
      flies: { dx: -1, dy: -2, ticks: 50 },
    },
    left: 100,
    top: 60,
  };

  function drawnAt(flushAge) {
    const { context, log } = createRecordingContext(null);
    drawLive(context, { live: [flock], look: { tick: 0, flushAge } });

    return log.filter((call) => call.startsWith('drawImage('));
  }

  it('stay unseen till then, fly up and away, and are gone', () => {
    expect(drawnAt(Infinity)).toEqual([]);
    expect(drawnAt(0)).toEqual(['drawImage(wings-up,100,60)']);
    expect(drawnAt(4)).toEqual(['drawImage(wings-down,96,52)']);
    expect(drawnAt(50)).toEqual([]);
  });
});

describe('a fire basket the morning puts out', () => {
  const frame = { ready: true, image: { recordingId: () => 'flame' } };
  const out = { ready: true, image: { recordingId: () => 'coals' } };
  const basketAt = (left) => ({
    art: { dressName: 'basket', frames: [frame], period: 6 },
    left,
    top: 130,
  });
  const lefts = Array.from({ length: 16 }, (_, i) => i * 16);
  const firstOut = lefts.find((left) => tileHash(left, 130) % 4 === 0);
  const lastOut = lefts.find((left) => tileHash(left, 130) % 4 === 3);

  function shown(left, age) {
    const { context, log } = createRecordingContext(null);
    const daybreak = { pieces: ['basket'], out, stagger: 45, age };
    drawLive(context, { live: [basketAt(left)], look: { tick: 0, daybreak } });

    return log.find((call) => call.startsWith('drawImage('));
  }

  it('shows its coals once its turn comes, one whose turn is later burning on till then', () => {
    expect(shown(firstOut, 0)).toBe(`drawImage(coals,${firstOut},130)`);
    expect(shown(lastOut, 0)).toBe(`drawImage(flame,${lastOut},130)`);
    expect(shown(lastOut, 135)).toBe(`drawImage(coals,${lastOut},130)`);
  });

  it('burns while the boss is still up', () => {
    expect(shown(firstOut, -1)).toBe(`drawImage(flame,${firstOut},130)`);
  });
});

describe('a lamp that waits to be passed', () => {
  const lamp = {
    art: {
      image: image('unlit'),
      frames: [{ ready: true, image: image('flame') }],
      period: 6,
      wakes: 'passed',
    },
    left: 50,
    top: 40,
  };

  function shown(look) {
    const { context, log } = createRecordingContext(null);
    drawLive(context, { live: [lamp], look: { tick: 0, ...look } });

    return log.filter((call) => call.startsWith('drawImage('));
  }

  it('stands dark until it burns, and then in its flame', () => {
    expect(shown({ burns: () => false })).toEqual(['drawImage(unlit,50,40)']);
    expect(shown({ burns: (piece) => piece === lamp })).toEqual(['drawImage(flame,50,40)']);
  });

  it('stands dark on a road that lights none', () => {
    expect(shown({})).toEqual(['drawImage(unlit,50,40)']);
  });
});

describe('a thing that hovers on its wings', () => {
  const frame = { ready: true, image: image('dragonfly') };
  const dragonfly = {
    art: {
      image: image('dragonfly'),
      frames: [frame],
      period: 3,
      hover: { reach: [6, 3], period: 150 },
    },
    left: 40,
    top: 60,
  };

  function spot(tick) {
    const { context, log } = createRecordingContext(null);
    drawLive(context, { live: [dragonfly], look: { tick } });
    const [x, y] = log
      .find((call) => call.startsWith('drawImage('))
      .slice(10, -1)
      .split(',')
      .slice(1);

    return [Number(x) - dragonfly.left, Number(y) - dragonfly.top];
  }

  it('drifts about its spot, never further than its reach, and not as a still picture', () => {
    const spots = Array.from({ length: 150 }, (_, tick) => spot(tick));

    expect(spots.every(([x, y]) => Math.abs(x) <= 6 && Math.abs(y) <= 3)).toBe(true);
    expect(new Set(spots.map(String)).size).toBeGreaterThan(8);
  });
});

describe('a cloth that bends in the wind', () => {
  const frame = (name) => ({ ready: true, image: { recordingId: () => name } });
  const clothIn = (wind) => ({
    art: { image: null, frames: [frame('hanging'), frame('streaming')], period: 4, wind },
    left: 100,
    top: 60,
  });

  function shown(wind, look) {
    const { context, log } = createRecordingContext(null);
    drawLive(context, { live: [clothIn(wind)], look: { tick: 0, ...look } });

    return log.find((call) => call.startsWith('drawImage('));
  }

  it("streams while a gust blows, or, on a boss's road, from when he turns", () => {
    expect(shown(true, { gusting: true })).toBe('drawImage(streaming,100,60)');
    expect(shown(true, { turned: true })).toBe('drawImage(hanging,100,60)');
    expect(shown('turned', { turned: true })).toBe('drawImage(streaming,100,60)');
    expect(shown('turned', { gusting: true })).toBe('drawImage(hanging,100,60)');
  });
});
