import { describe, expect, it } from 'vitest';
import { PAINTED_THEMES } from '../../../../src/art/painted-themes/index.js';
import { POOL_SCENE } from '../../../../src/data/backdrops/tonle-sap-scene-pool.js';
import { drawFirstLight, lightBands } from '../../../../src/render/scene/first-light.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const { daybreak } = POOL_SCENE;
const image = { width: 427, height: 216, recordingId: () => 'sky' };
const plate = { ready: true, parallax: 0.03, image };

function drawnAt(share, own = daybreak) {
  const { context, log } = createRecordingContext(null);
  const where = { span: { from: 0 }, cameraX: 0 };
  drawFirstLight(context, { daybreak: own, plate, theme: 'tonleSap', share, where });

  return log;
}

describe('the first light after a storm', () => {
  it('lies low: band under band it grows, all the way down to the water', () => {
    const bands = lightBands(daybreak.lowLight);
    const alphas = bands.map(({ alpha }) => alpha);
    const last = bands.at(-1);

    expect(alphas).toEqual([...alphas].sort((one, two) => one - two));
    expect(last.alpha).toBe(daybreak.lowLight.alpha);
    expect(last.y + last.height).toBe(daybreak.lowLight.rows[1]);
  });

  it('comes in by whole tones, and none of it while the storm goes on', () => {
    expect(drawnAt(0)).toEqual([]);
    expect(drawnAt(0.1)).toEqual([]);
    expect(drawnAt(0.3)).toEqual(drawnAt(0.36));
    expect(drawnAt(0.3)).not.toEqual(drawnAt(0.4));
  });

  it('is nothing to a daybreak that asks for neither', () => {
    expect(drawnAt(1, { fade: 100 })).toEqual([]);
  });

  it("has its colour in the road's own palette", () => {
    expect(PAINTED_THEMES.tonleSap.grade[daybreak.lowLight.color]).toBeDefined();
  });
});
