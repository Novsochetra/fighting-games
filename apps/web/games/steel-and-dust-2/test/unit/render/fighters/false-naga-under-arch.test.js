import { describe, expect, it } from 'vitest';
import { FALSE_NAGA_LIES } from '../../../../src/data/enemies/false-naga-sheet.js';
import { drawThroughArch } from '../../../../src/render/fighters/false-naga-under-arch.js';
import {
  drawUnderWater,
  rowInArch,
} from '../../../../src/render/fighters/false-naga-under-water.js';
import { waterOverIt } from '../../../../src/sim/bosses/false-naga-places.js';
import { knockOut } from '../../../../src/sim/combat/knock-out.js';
import { runTicks } from '../../../support/test-game.js';
import { across, playMove, itIsUp } from '../../../support/false-naga-game.js';
import { falseNagaView } from '../../../support/false-naga-view.js';
import { recordingPainter } from '../fx/fx-recorder.js';

const CROWN_OF_THE_ARCH = 151;
const COIL_UNDER_ITS_ROW = 22;

describe('the False Naga’s coil through the mouth of an arch', () => {
  it('is seen under the stones it stands behind and nowhere past their ends', () => {
    const { game, boss } = itIsUp({ at: 'middle' });
    playMove(game, boss, 'falseNagaBite', 20);
    const { painter, log } = recordingPainter();
    drawThroughArch(painter, { game, fighter: boss, view: falseNagaView() });
    const [left, top, width] = log
      .find((entry) => entry.startsWith('rect('))
      .slice(5, -1)
      .split(',')
      .map(Number);

    expect(top).toBeGreaterThan(136);
    expect(top).toBeLessThan(waterOverIt(game, boss.x) - 10);
    expect([left, left + width]).toEqual([across(8), across(200)]);
  });

  it('is all there is of it there: its coil stays under the vault, whatever it does over it', () => {
    for (const [move, ticks] of [
      ['falseNagaBite', 20],
      ['hotShots', 60],
      ['droneCall', 60],
      ['overheats', 60],
    ]) {
      const { game, boss } = itIsUp({ at: 'middle' });
      playMove(game, boss, move, ticks);
      const coil = rowInArch(game, boss);

      expect(coil, move).toBeGreaterThanOrEqual(CROWN_OF_THE_ARCH - 4);
      expect(coil, move).toBeLessThan(CROWN_OF_THE_ARCH + 14);
    }
  });

  it('keeps its coil as deep in the lake when it lies dead, raised to the paving', () => {
    const { game, boss } = itIsUp({ at: 'middle' });
    const standing = rowInArch(game, boss);
    knockOut(game, boss, 1);
    while (boss.yielding.phase !== 'falseNagaLies') {
      runTicks(game, 1);
    }

    expect(rowInArch(game, boss) - standing).toBe(FALSE_NAGA_LIES.raised);
  });

  it('is as solid as it is over the water, darker under its line and gone before its own foot', () => {
    const { game, boss } = itIsUp({ at: 'middle' });
    const { painter, log } = recordingPainter();
    drawUnderWater(painter, { game, fighter: boss, view: falseNagaView() });

    expect(log.some((entry) => /^drawImage.*falseNaga/.test(entry))).toBe(true);
    expect(log.some((entry) => entry.startsWith('globalAlpha='))).toBe(false);

    const washes = log.filter((entry) => entry.startsWith('globalCompositeOperation='));
    expect(washes.slice(0, 2).map((entry) => entry.split('=')[1])).toEqual([
      'source-atop',
      'destination-out',
    ]);

    const lost = log.find((entry) => entry.includes('.stop(1,rgba(0, 0, 0, 1)'));
    const [, line, , last] = lost
      .slice(lost.indexOf('(') + 1)
      .split(',')
      .map(parseFloat);
    expect(line).toBe(waterOverIt(game, boss.x));
    expect(last).toBeLessThanOrEqual(rowInArch(game, boss) + COIL_UNDER_ITS_ROW + 5);
  });
});
