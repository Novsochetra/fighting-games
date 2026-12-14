import { describe, expect, it } from 'vitest';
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
