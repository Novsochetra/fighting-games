import { describe, expect, it } from 'vitest';
import { drawSkyAbove } from '../../../../src/render/ride/band-top.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const image = { width: 500, height: 216, recordingId: () => 'sky' };

function sceneWith(plate) {
  const zones = [
    { left: 0, right: 400, scene: 'hill' },
    { left: 400, right: 800, scene: 'cove' },
  ];
  const zoneScenes = { byName: { cove: { plate: { ready: true, image, parallax: 0, ...plate } } } };

  return { mission: { zones, length: 800 }, backdrop: { zoneScenes } };
}

function strips({ plate = { offsetY: 18 }, top = 100, rows = 48 } = {}) {
  const { context, log } = createRecordingContext(null);

  drawSkyAbove({ context }, { scene: sceneWith(plate), index: 1, cameraX: 400, top, rows });

  return log.filter((call) => /^(translate|scale|drawImage)/.test(call));
}

describe("the far sky over the top of a zone rising in under a cave's lip", () => {
  it("goes on from its plate's plain top rows, turned over and back in turn", () => {
    expect(strips()).toEqual([
      'translate(0,82)',
      'drawImage(sky,0,0,500,18,0,0,500,18)',
      'translate(0,82)',
      'scale(1,-1)',
      'drawImage(sky,0,0,500,18,0,0,500,18)',
      'translate(0,46)',
      'drawImage(sky,0,0,500,18,0,0,500,18)',
    ]);
  });

  it('turns its first strip over when the plate stands at the screen top', () => {
    expect(strips({ plate: { offsetY: 0 }, rows: 16 })).toEqual([
      'translate(0,100)',
      'scale(1,-1)',
      'drawImage(sky,0,0,500,16,0,0,500,16)',
    ]);
  });

  it('draws nothing while the zone is off the screen or already up to its top', () => {
    expect(strips({ top: 300 })).toEqual([]);
    expect(strips({ top: 0 })).toEqual([]);
  });
});
