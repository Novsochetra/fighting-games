import { describe, expect, it } from 'vitest';
import { AP_LASH } from '../../../src/data/ap.js';
import { AP_HAZARD_DRAWERS } from '../../../src/render/fx/ap-hazards.js';
import { createPainter } from '../../../src/render/painter.js';
import { createRecordingContext } from '../../support/recording-canvas.js';

const WIDE = 40;
const pictureOf = (name) => ({
  ready: true,
  image: { width: WIDE, height: 52, recordingId: () => name },
});
const fx = Object.fromEntries(['ap-lash', 'ap-lash-turned'].map((name) => [name, pictureOf(name)]));
const road = { backdrop: { zoneScenes: { fx } }, fences: [] };

// the picture of the bright edge that is drawn, and how far before her its middle is; null when it is left out
function edgeAt({ reach, tip, turned = false }) {
  const { context, log } = createRecordingContext(null);
  const lash = { x: 200 + tip, seenAt: 164, from: 200, reach, direction: 1, time: 5, turned };
  AP_HAZARD_DRAWERS.apLash(createPainter(context), lash, null, road);
  const [, name, left] = log.join('\n').match(/drawImage\(([\w-]+),0,0,40,52,(-?[\d.]+)/) ?? [];

  return name ? { name, ahead: Number(left) + WIDE / 2 - 200 } : null;
}

describe('the bright edge of her lash', () => {
  it('rides on the tips of her hair', () => {
    for (const tip of [60, AP_LASH.reach]) {
      const { ahead } = edgeAt({ reach: AP_LASH.reach, tip });
      expect(tip - ahead).toBeGreaterThanOrEqual(0);
      expect(ahead + WIDE / 2 - tip).toBeLessThan(WIDE / 2);
    }
  });

  it('ends at the stone that stops her, and is never across her face', () => {
    expect(edgeAt({ reach: 72, tip: 72 }).ahead + 10).toBeLessThanOrEqual(72);
    expect(edgeAt({ reach: 72, tip: 30 })).toBeNull();
    expect(edgeAt({ reach: 40, tip: 40 })).toBeNull();
  });

  it('is jade once she is half beaten', () => {
    expect(edgeAt({ reach: AP_LASH.reach, tip: 86 }).name).toBe('ap-lash');
    expect(edgeAt({ reach: AP_LASH.reach, tip: 86, turned: true }).name).toBe('ap-lash-turned');
  });
});
