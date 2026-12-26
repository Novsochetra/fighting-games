import { describe, expect, it } from 'vitest';
import { drawDeepShape } from '../../../../src/render/fighters/false-naga-deep.js';
import { underTheLine } from '../../../../src/render/fighters/false-naga-waters.js';
import { waterOverIt } from '../../../../src/sim/bosses/false-naga-places.js';
import { COMES_ABOUT, endSwim } from '../../../../src/sim/bosses/false-naga-swim.js';
import { itIsUp } from '../../../support/false-naga-game.js';
import { falseNagaView } from '../../../support/false-naga-view.js';
import { recordingPainter } from '../fx/fx-recorder.js';

function drawnAs(swim, { goneFor = null } = {}) {
  const view = falseNagaView();
  for (const name of ['falseNagaDeep', 'falseNagaTurn']) {
    view.fxSheets.images[name] = { recordingId: () => name };
    view.fxSheets.ready[name] = true;
  }

  const { game, boss } = itIsUp();
  boss.pool.swim = { x: boss.x, down: 0, facing: 1, turned: COMES_ABOUT, time: 40, ...swim };
  if (goneFor !== null) {
    endSwim(game, boss.pool);
    game.tickCount += goneFor;
  }

  const { painter, log } = recordingPainter();
  drawDeepShape(painter, { game, view, fighter: boss });

  return {
    images: log.filter((entry) => entry.startsWith('drawImage')),
    isFlipped: log.some((entry) => entry.startsWith('scale(-')),
    alphas: log
      .filter((entry) => entry.startsWith('globalAlpha='))
      .map((entry) => Number(entry.split('=')[1])),
    row: Number(
      log
        .find((entry) => entry.startsWith('translate('))
        ?.split(',')[1]
        .slice(0, -1),
    ),
  };
}

describe('the long dark shape under the lake', () => {
  it('swims head first', () => {
    const [right, left] = [1, -1].map((facing) => drawnAs({ facing }));

    expect([right, left].map(({ images }) => images[0])).toEqual([
      expect.stringContaining('falseNagaDeep'),
      expect.stringContaining('falseNagaDeep'),
    ]);
    expect([right.isFlipped, left.isFlipped]).toEqual([false, true]);
  });

  it('comes about in a hairpin, whose pictures are painted to the left', () => {
    const [right, left] = [1, -1].map((facing) => drawnAs({ facing, turned: 0 }));

    expect(right.images[0]).toContain('falseNagaTurn');
    expect([right.isFlipped, left.isFlipped]).toEqual([true, false]);
    expect(drawnAs({ turned: COMES_ABOUT - 1 }).images[0]).toContain('falseNagaTurn');
  });

  it('bends round deeper than it swims, so that the line of the lake never cuts its back flat', () => {
    expect(drawnAs({ turned: 0 }).row).toBeGreaterThan(drawnAs({}).row + 6);
  });

  it('comes up out of the depth it dived to', () => {
    expect(drawnAs({ time: 1 }).row).toBeGreaterThan(drawnAs({ time: 20 }).row + 10);
  });

  it('goes back into the depth as it turns up out of the lake, and never blinks off', () => {
    const [swims, leaves, fades] = [{}, { goneFor: 1 }, { goneFor: 7 }].map((how) =>
      drawnAs({}, how),
    );

    expect(leaves.images).toHaveLength(1);
    expect(Math.min(...leaves.alphas)).toBeGreaterThan(0.8);
    expect(Math.min(...fades.alphas)).toBeLessThan(0.5);
    expect(fades.row).toBeGreaterThan(swims.row);
    expect(drawnAs({}, { goneFor: 12 }).images).toEqual([]);
  });

  it('is seen under the line of every water, all along the screen', () => {
    const { game } = itIsUp();
    const rects = [];
    underTheLine(game)({ rect: (left, top, width) => rects.push({ left, top, width }) });

    for (const { left, top, width } of rects) {
      expect(top).toBeGreaterThan(waterOverIt(game, left + width / 2));
    }

    expect(rects.slice(1).map(({ left }) => left)).toEqual(
      rects.slice(0, -1).map(({ left, width }) => left + width),
    );
  });
});
