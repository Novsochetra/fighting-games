import { describe, expect, it } from 'vitest';
import { FALSE_NAGA_LIES } from '../../../../src/data/enemies/false-naga-sheet.js';
import { drawFoamBefore } from '../../../../src/render/fighters/false-naga-foam.js';
import { waterOverIt } from '../../../../src/sim/bosses/false-naga-places.js';
import { knockOut } from '../../../../src/sim/combat/knock-out.js';
import { itIsUp } from '../../../support/false-naga-game.js';
import { falseNagaView } from '../../../support/false-naga-view.js';
import { runTicks } from '../../../support/test-game.js';
import { createPainter } from '../../../../src/render/painter.js';
import { RecordingCanvas } from '../../../support/recording-canvas.js';
import { recordingPainter } from '../fx/fx-recorder.js';

const FOAM = { recordingId: () => 'falseNagaFoam' };

function foamView() {
  const { fxSheets } = falseNagaView();
  Object.assign(fxSheets, { images: { falseNagaFoam: FOAM }, ready: { falseNagaFoam: true } });

  return { fxSheets };
}

function ringRow(game, boss) {
  const { painter, log } = recordingPainter();
  drawFoamBefore(painter, { game, fighter: boss, view: foamView() });
  const ring = log.find((entry) => entry.startsWith('translate('));

  return Number(ring.slice(0, -1).split(',')[1]);
}

describe('the foam the False Naga stands in', () => {
  it('goes up with its coil in the open pool as it lies dead, and never leaves a gap under it', () => {
    const { game, boss } = itIsUp({ at: 'right' });
    const standing = ringRow(game, boss) - Math.round(waterOverIt(game, boss.x));
    knockOut(game, boss, 1);
    while (boss.yielding.phase !== 'falseNagaLies') {
      runTicks(game, 1);
    }

    const lying = ringRow(game, boss) - Math.round(waterOverIt(game, boss.x));
    expect(standing - lying).toBe(FALSE_NAGA_LIES.raised);
  });

  it('goes round behind the torn stones that reach into the open pool, and never lies on them', () => {
    const { game, boss } = itIsUp({ at: 'right' });
    const lake = new RecordingCanvas();
    const painter = createPainter(recordingPainter().context, () => lake);
    const stones = { ready: true, image: { recordingId: () => 'is-joins' } };
    const backdrops = { neakPean: { tiles: { dress: { 'is-joins': stones } } } };
    drawFoamBefore(painter, { game, fighter: boss, view: { ...foamView(), backdrops } });

    const { log } = lake.recording;
    const drawnAt = (name) => log.findIndex((entry) => entry.startsWith(`drawImage(${name},`));
    expect(drawnAt('falseNagaFoam')).toBeGreaterThan(-1);
    expect(drawnAt('is-joins')).toBeGreaterThan(drawnAt('falseNagaFoam'));
    expect(log[drawnAt('is-joins') - 1]).toBe('globalCompositeOperation=destination-out');
  });
});
