import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { drawTempleBoulders } from '../../../src/render/scene/temple-boulders.js';
import { pictureRecorder } from '../../support/picture-recorder.js';

const QUARTER_TURN = 36;

function boulderDrawn(theme, rolled) {
  const missionIndex = MISSIONS.findIndex((mission) => mission.theme === theme);
  const recorder = pictureRecorder();
  const lakeSheets = {
    ready: { pbBoulder: true },
    images: { pbBoulder: { name: 'pb-boulder' } },
  };
  const boulders = [{ state: 'rolling', x: 100, y: 184, rolled }];
  const game = { missionIndex, boulders, terrain: null, tickCount: 0 };
  drawTempleBoulders(recorder.painter, { fxSheets: null, lakeSheets }, { game, cameraX: 0 });

  return recorder.drawn;
}

describe('a boulder on a road with a stone of its own', () => {
  it('is drawn from that stone, never mirrored', () => {
    const [picture] = boulderDrawn('phnomBanan', 0);

    expect(picture).toMatchObject({ name: 'pb-boulder', sourceX: 0 });
    expect(picture.isFlipped).toBeFalsy();
  });

  it('turns to the left as it rolls and is itself again after a quarter turn', () => {
    const frames = [0, 0.3, 0.55, 0.8, 1.02].map(
      (turned) => boulderDrawn('phnomBanan', QUARTER_TURN * turned)[0].sourceX / 45,
    );

    expect(frames).toEqual([0, 3, 2, 1, 0]);
  });
});
