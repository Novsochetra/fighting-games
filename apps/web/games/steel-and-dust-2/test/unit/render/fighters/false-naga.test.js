import { describe, expect, it } from 'vitest';
import { drawFalseNaga, drawFalseNagaMark } from '../../../../src/render/fighters/false-naga.js';
import { runTicks } from '../../../support/test-game.js';
import { across, playMove, itIsUp } from '../../../support/false-naga-game.js';
import { falseNagaView } from '../../../support/false-naga-view.js';
import { boundsOf, drawnRects, offGrid, recordingPainter } from '../fx/fx-recorder.js';

function marksOf(game, boss) {
  const { painter, log } = recordingPainter();
  drawFalseNagaMark(painter, { game, fighter: boss, view: falseNagaView() });

  return drawnRects(log);
}

describe('what tells of the False Naga', () => {
  const puddlesOf = (game, boss) => {
    const { painter, log } = recordingPainter();
    const view = falseNagaView();
    view.fxSheets.images.falseNagaPuddle = { recordingId: () => 'puddle' };
    view.fxSheets.ready.falseNagaPuddle = true;
    drawFalseNagaMark(painter, { game, fighter: boss, view });

    return log.flatMap((entry, i) =>
      entry.startsWith('drawImage(puddle') ? [Number(log[i - 2].slice(10).split(',')[0])] : [],
    );
  };

  it('is wet stones along the paving before its tail falls, no further', () => {
    const { game, boss } = itIsUp({ at: 'right', hero: 60 });
    playMove(game, boss, 'bladeTail', 46);
    const lane = puddlesOf(game, boss);

    expect(Math.min(...lane)).toBeGreaterThanOrEqual(across(0));
    expect(Math.min(...lane)).toBeLessThan(across(42));
    expect(Math.max(...lane)).toBeLessThanOrEqual(across(190));
  });

  it('is both halves of the paving when it strikes it from the middle', () => {
    const { game, boss } = itIsUp({ at: 'middle', hero: 60 });
    playMove(game, boss, 'bladeTail', 46);
    const lane = puddlesOf(game, boss);

    expect(Math.min(...lane)).toBeLessThan(across(42));
    expect(Math.max(...lane)).toBeGreaterThan(across(150));
  });

  it('is its shadow on the stones ahead of it as it leaps', () => {
    const { game, boss } = itIsUp({ at: 'right', hero: 140 });
    game.player.invincible = 9999;
    playMove(game, boss, 'leapCall', 1);
    for (let i = 0; i < 200 && !(boss.move?.id === 'poolLeap' && boss.moveTime === 16); i++) {
      runTicks(game, 1);
    }

    const shadow = marksOf(game, boss);
    const { left, right } = boundsOf(shadow);
    expect(offGrid(shadow)).toEqual([]);
    expect((left + right) / 2).toBeLessThan(boss.x - 10);
  });

  it('is nothing of it at all once it has sunk', () => {
    const { game, boss } = itIsUp();
    boss.yielding = { phase: 'rest', time: 1 };
    const { painter, log } = recordingPainter();
    drawFalseNaga(painter, { game, view: { enemySheets: null }, fighter: boss, cameraX: 0 });

    expect(log.filter((entry) => entry.startsWith('drawImage'))).toEqual([]);
  });
});
