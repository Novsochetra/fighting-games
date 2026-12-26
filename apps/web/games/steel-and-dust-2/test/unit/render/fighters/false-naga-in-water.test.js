import { describe, expect, it } from 'vitest';
import { drawFalseNagaBody } from '../../../../src/render/fighters/false-naga-body.js';
import { drawFalseNaga, drawFalseNagaMark } from '../../../../src/render/fighters/false-naga.js';
import { waterOverIt } from '../../../../src/sim/bosses/false-naga-places.js';
import { across, playMove, itIsUp } from '../../../support/false-naga-game.js';
import { falseNagaView } from '../../../support/false-naga-view.js';
import { runTicks } from '../../../support/test-game.js';
import { createPainter } from '../../../../src/render/painter.js';
import { RecordingCanvas } from '../../../support/recording-canvas.js';
import { recordingPainter } from '../fx/fx-recorder.js';

function drawnWith(draw, { game, boss }) {
  const { painter, log } = recordingPainter();
  draw(painter, { game, fighter: boss, view: falseNagaView(), cameraX: game.camera.x });

  return log;
}

const numbersOf = (entry) =>
  entry
    .slice(entry.indexOf('(') + 1, -1)
    .split(',')
    .map(Number);

const rectsOf = (log) => log.filter((entry) => entry.startsWith('rect(')).map(numbersOf);

// what is let through of its pictures, as rects of [x, y, width, height]
function clipsOf(log) {
  const last = log.findIndex((entry) => entry.startsWith('clip('));

  return rectsOf(log.slice(0, last));
}

describe('the False Naga in the water', () => {
  it.each(['left', 'middle', 'right'])(
    'swims from the %s with nothing of it over the line',
    (at) => {
      const { game, boss } = itIsUp({ at, hero: 130 });
      playMove(game, boss, 'deepGlide', 30);
      for (let i = 0; i < 40; i++) {
        runTicks(game, 1);
        const log = drawnWith(drawFalseNagaMark, { game, boss });
        const { x } = boss.pool.swim;
        const here = clipsOf(log).filter(([left, , width]) => x >= left && x < left + width);

        for (const [, top] of here) {
          expect(top).toBeGreaterThan(waterOverIt(game, x));
        }
      }
    },
  );

  it('stands behind the stones as deep as they are, and past their end in the open pool', () => {
    const { game, boss } = itIsUp({ at: 'middle' });
    playMove(game, boss, 'falseNagaBite', 20);
    const rects = rectsOf(drawnWith(drawFalseNaga, { game, boss }));
    const at = rects.findIndex(([, top, , tall]) => top === 0 && tall === 146);
    const [behind, past] = rects.slice(at);

    expect(behind[0] + behind[2]).toBe(across(200));
    expect(past).toEqual([across(200), 0, expect.any(Number), waterOverIt(game, across(232))]);
  });

  it('is cut off at the line of each water it leaps out of or into, never by the end of the paving', () => {
    const { game, boss } = itIsUp({ at: 'middle' });
    boss.pool.leap = { from: across(232), to: across(118) };
    const over = rectsOf(drawnWith(drawFalseNaga, { game, boss })).filter(([, top]) => top === 0);
    const endAt = (x) => over.find(([left, , width]) => x >= left && x < left + width)?.[3];

    expect(endAt(across(118))).toBe(waterOverIt(game, across(118)));
    expect(endAt(across(232))).toBe(waterOverIt(game, across(232)));
  });

  it('lies behind the stones in the water too: they are cut out of the sheet it is drawn on', () => {
    const { game, boss } = itIsUp({ at: 'middle' });
    const sheets = [];
    const { context, log } = recordingPainter();
    const painter = createPainter(context, (width, height) => {
      sheets.push(Object.assign(new RecordingCanvas(), { width, height }));

      return sheets.at(-1);
    });
    const stones = { ready: true, image: { recordingId: () => 'is-joins' } };
    const view = { ...falseNagaView(), backdrops: { neakPean: { tiles: { dress: {} } } } };
    view.backdrops.neakPean.tiles.dress['is-joins'] = stones;
    drawFalseNagaMark(painter, { game, fighter: boss, view, cameraX: game.camera.x });

    const [lake] = sheets;
    const last = lake.recording.log.slice(-3);
    expect(last).toEqual([
      'globalCompositeOperation=destination-out',
      `drawImage(is-joins,${across(0)},136)`,
      'globalCompositeOperation=source-over',
    ]);
    expect(log.some((entry) => entry.startsWith(`drawImage(${lake.recordingId()}`))).toBe(true);
  });

  it('shows no loose tip of its blade beside a pedestal, and the whole blade once that is gone', () => {
    const { game, boss } = itIsUp({ at: 'middle', hero: 60 });
    const cutsBlade = () =>
      rectsOf(drawnWith(drawFalseNaga, { game, boss })).some(
        ([left, top, , tall]) => left === boss.x + 56 && top === 110 && tall === 216,
      );

    expect(cutsBlade()).toBe(true);
    game.terrain = { ...game.terrain, platforms: [] };
    expect(cutsBlade()).toBe(false);
  });

  it('comes up level with the paving in the open pool to lay its neck on it', () => {
    const { game, boss } = itIsUp({ at: 'right' });
    expect(boss.y).toBe(146);
    playMove(game, boss, 'overheats', 60);

    expect(boss.y).toBe(136);
    expect(boss.pool.lean.row).toBe(136);
  });
});

describe('a blow on it, as it is drawn', () => {
  const at = { id: 'falseNaga', frame: ['slap', 0], x: 100, y: 136, facing: 1, size: 1 };
  const bodyOf = (fighter) => {
    const { painter, log } = recordingPainter();
    drawFalseNagaBody(painter, falseNagaView().enemySheets, { fighter, at });

    return log;
  };

  const picturesOf = (log) => log.filter((entry) => entry.startsWith('drawImage('));

  it('is no wash and no rim of light while its plates take it: its own colours alone', () => {
    const own = picturesOf(bodyOf({ armorFlash: 0, flashTime: 0 }));

    expect(own.length).toBeGreaterThan(0);
    expect(picturesOf(bodyOf({ armorFlash: 12, flashTime: 0 }))).toEqual(own);
  });

  it('lights up what is light on it and leaves its cables and outline dark', () => {
    expect(bodyOf({ armorFlash: 0, flashTime: 4 })).toContain('globalCompositeOperation=overlay');
  });
});
