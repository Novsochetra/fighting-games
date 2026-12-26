import { describe, expect, it } from 'vitest';
import { FX_SPRITES } from '../../../../src/data/fx-sprites.js';
import { drawSwell } from '../../../../src/render/fighters/false-naga-swell.js';
import { waterAtIt } from '../../../../src/sim/bosses/false-naga-places.js';
import { swellUp } from '../../../../src/sim/bosses/false-naga-swell.js';
import { itIsUp } from '../../../support/false-naga-game.js';
import { falseNagaView } from '../../../support/false-naga-view.js';
import { recordingPainter } from '../fx/fx-recorder.js';

// the first row of its sheet that any of its pictures has a drop on
const FIRST_DROP = 10;

function reachAt(high) {
  const { game, boss } = itIsUp({ at: 'right' });
  const view = falseNagaView();
  view.fxSheets.images.falseNagaSwell = { recordingId: () => 'falseNagaSwell' };
  view.fxSheets.ready.falseNagaSwell = true;
  swellUp(game, boss, { x: boss.x, high });

  const { painter, log } = recordingPainter();
  drawSwell(painter, { game, view, fighter: boss });
  const place = log.find((entry) => entry.startsWith('translate('));
  const row = Number(place.slice(0, -1).split(',')[1]);

  return waterAtIt(game, boss.x) - (row - FX_SPRITES.falseNagaSwell.anchorY + FIRST_DROP);
}

describe('the hill of water over what comes up', () => {
  it('comes up out of the lake crest first, and is never there whole from one tick to the next', () => {
    expect(reachAt(0)).toBeLessThanOrEqual(1);

    const reaches = [0, 0.005, 0.02, 0.05, 0.1, 0.2, 0.34].map(reachAt);
    expect(reaches).toEqual([...reaches].sort((low, high) => low - high));
    expect(reaches[reaches.length - 1]).toBeGreaterThan(45);
  });
});
