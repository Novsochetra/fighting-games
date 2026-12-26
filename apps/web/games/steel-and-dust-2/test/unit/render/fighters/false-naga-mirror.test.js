import { describe, expect, it } from 'vitest';
import { drawInMirror } from '../../../../src/render/fighters/false-naga-mirror.js';
import { drawnAt } from '../../../../src/sim/bosses/false-naga-seat.js';
import { waterOverIt } from '../../../../src/sim/bosses/false-naga-places.js';
import { itIsUp, playMove } from '../../../support/false-naga-game.js';
import { falseNagaView } from '../../../support/false-naga-view.js';
import { recordingPainter } from '../fx/fx-recorder.js';

function mirrored({ game, boss }) {
  const { painter, log } = recordingPainter();
  const fighter = { ...boss, ...drawnAt(boss) };
  drawInMirror(painter, { game, view: falseNagaView(), fighter });

  return log;
}

const pictures = (log) => log.filter((call) => call.startsWith('drawImage'));

describe('the False Naga in the mirror of the open pool', () => {
  it('is there while the pool has lifted it for its blow and its rest', () => {
    const { game, boss } = itIsUp({ at: 'right', hero: 130 });
    playMove(game, boss, 'bladeTail', 50);
    const log = mirrored({ game, boss });
    const rows = log
      .filter((call) => call.startsWith('rect('))
      .map((call) => Number(call.slice(5, -1).split(',')[1]));

    expect(pictures(log).length).toBeGreaterThan(0);
    expect(Math.min(...rows)).toBeGreaterThanOrEqual(Math.round(waterOverIt(game, boss.x)));
    expect(new Set(rows).size).toBe(rows.length);
  });

  it('is not where its own coil is still seen through the water, nor behind the stones', () => {
    const standing = itIsUp({ at: 'right', hero: 130 });
    expect(pictures(mirrored(standing))).toEqual([]);

    const behind = itIsUp({ at: 'middle', hero: 130 });
    playMove(behind.game, behind.boss, 'bladeTail', 50);
    expect(pictures(mirrored(behind))).toEqual([]);
  });
});
