import { describe, expect, it } from 'vitest';
import { VIEW_WIDTH } from '../../../../src/config.js';
import { drawZonePlates } from '../../../../src/render/scene/zone-plates.js';
import { sceneSpan } from '../../../../src/render/scene/zone-scenes.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const plate = (name) => ({
  ready: true,
  parallax: 0.04,
  image: { width: 800, recordingId: () => `img(${name})` },
});
const MISSION = {
  length: 3000,
  zones: [
    { left: 300, right: 1068, scene: 'yard' },
    { left: 1368, right: 2136, scene: 'roof' },
  ],
};
const zoneScenes = { byName: { yard: { plate: plate('yard') }, roof: { plate: plate('roof') } } };

// the alpha each plate is laid at, with the middle of the screen at `middle`
function platesAt(middle) {
  const { context, log } = createRecordingContext(null);
  const painter = { context };
  drawZonePlates(painter, () => {}, {
    mission: MISSION,
    zoneScenes,
    cameraX: middle - VIEW_WIDTH / 2,
  });

  let alpha = 1;
  const laid = {};
  for (const entry of log) {
    if (entry.startsWith('globalAlpha=')) {
      alpha = Number(entry.slice('globalAlpha='.length));
    } else if (entry.startsWith('drawImage(img(')) {
      laid[entry.slice('drawImage(img('.length, entry.indexOf(')'))] = alpha;
    }
  }

  return laid;
}

describe("the zones' far plates", () => {
  const end = sceneSpan(MISSION, 0).to;

  it("show the zone the screen's middle is in, alone until the last half screen of its stretch", () => {
    expect(platesAt(600)).toEqual({ yard: 1 });
  });

  it("fade the next zone's in over that last half screen", () => {
    expect(platesAt(end - VIEW_WIDTH / 4)).toEqual({ yard: 1, roof: 0.5 });
    expect(platesAt(end + 10)).toEqual({ roof: 1 });
  });
});
