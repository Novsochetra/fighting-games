import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { createPainter } from '../../../../src/render/painter.js';
import { drawGoArrow } from '../../../../src/render/hud/alerts.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

function drawsArrow(isLoud, banner) {
  const missionIndex = MISSIONS.findIndex(({ outlinedWords }) => Boolean(outlinedWords) === isLoud);
  const { context, log } = createRecordingContext(null);
  const game = {
    ...{ missionIndex, banner, tickCount: 8, goArrowTime: 150, arena: null },
    stage: { zoneIndex: 1, waveIndex: -1 },
  };
  drawGoArrow(createPainter(context), game);

  return log.length > 0;
}

describe('the arrow on to the next zone', () => {
  it('waits for the word over the road to go, where both would stand in one sky', () => {
    expect(drawsArrow(true, { text: 'Go!' })).toBe(false);
    expect(drawsArrow(true, null)).toBe(true);
  });

  it('comes with the word on the roads played before', () => {
    expect(drawsArrow(false, { text: 'Go!' })).toBe(true);
  });
});
