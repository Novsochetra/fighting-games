import { describe, expect, it } from 'vitest';
import { VIEW_HEIGHT, VIEW_WIDTH } from '../../../../src/config.js';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import {
  clipInside,
  clipOutside,
  coversView,
  raggedX,
  zoneGroundStretches,
} from '../../../../src/render/scene/zone-grounds.js';
import { sceneSpan } from '../../../../src/render/scene/zone-scenes.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const KULEN = MISSIONS.find((mission) => mission.theme === 'phnomKulen');
const RIVER = KULEN.zones.findIndex((zone) => zone.scene === 'river');
const strip = (ready = true) => ({ ready, image: {}, top: 0 });

describe("a zone's own ground", () => {
  it('paves its zone from the middle of the road before it to the middle of the road after', () => {
    const span = sceneSpan(KULEN, RIVER);
    const [stretch] = zoneGroundStretches(KULEN, { river: strip() }, span.from);

    expect(stretch).toMatchObject({ from: span.from, to: span.to });
  });

  it('is laid only once it has loaded, and only while its stretch is in view', () => {
    const span = sceneSpan(KULEN, RIVER);

    expect(zoneGroundStretches(KULEN, { river: strip(false) }, span.from)).toEqual([]);
    expect(zoneGroundStretches(KULEN, { river: strip() }, span.to + 20)).toEqual([]);
    expect(zoneGroundStretches(KULEN, { river: strip() }, span.from - VIEW_WIDTH - 20)).toEqual([]);
  });

  it('meets the road on a ragged edge, never more than a few pixels off its line', () => {
    const offsets = Array.from({ length: VIEW_HEIGHT + 1 }, (_, y) => raggedX(100, y) - 100);

    expect(new Set(offsets).size).toBeGreaterThan(4);
    expect(Math.max(...offsets.map(Math.abs))).toBeLessThanOrEqual(11);
  });

  it('cuts its stretches out of the road around it with an even-odd clip', () => {
    const { context, log } = createRecordingContext(null);
    clipOutside(context, [{ from: 500, to: 800 }], { cameraX: 450 });

    expect(log[0]).toBe('beginPath()');
    expect(log).toContain('clip(evenodd)');
    expect(log.filter((call) => call === 'closePath()')).toHaveLength(1);
  });

  it('hides the road below only once grounds side by side fill the whole view', () => {
    const [start, middle, end] = [80, 100 + VIEW_WIDTH / 2, 120 + VIEW_WIDTH];

    expect(coversView([{ from: start, to: end }], 100)).toBe(true);
    expect(
      coversView(
        [
          { from: middle, to: end },
          { from: start, to: middle },
        ],
        100,
      ),
    ).toBe(true);
    expect(coversView([{ from: start, to: middle }], 100)).toBe(false);
    expect(
      coversView(
        [
          { from: start, to: middle },
          { from: middle + 1, to: end },
        ],
        100,
      ),
    ).toBe(false);
    expect(coversView([], 100)).toBe(false);
  });

  it('is cut to its ragged edge only while an edge of it is in view', () => {
    const clipsAt = (cameraX) => {
      const { context, log } = createRecordingContext(null);
      clipInside(context, { from: 0, to: 2000 }, cameraX);

      return log.filter((call) => call.startsWith('clip'));
    };

    expect(clipsAt(800)).toEqual([]);
    expect(clipsAt(0)).toHaveLength(1);
    expect(clipsAt(2000 - VIEW_WIDTH)).toHaveLength(1);
  });
});
