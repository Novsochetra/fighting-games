import { describe, expect, it } from 'vitest';
import { FX_SPRITES } from '../../../../src/data/fx-sprites.js';
import { loadEnemySprites } from '../../../../src/render/fighters/enemy-sheets.js';
import { loadFxSheets } from '../../../../src/render/fx/fx-sheets.js';
import { drawReed, drawReedsAhead, drawRisingDiver } from '../../../../src/render/fx/lurkers.js';
import { floodedTerrain } from '../../../support/flood-game.js';
import { withEverySheet } from '../../../support/every-sheet.js';
import { FakeImage } from '../../../support/fake-image.js';
import { RecordingCanvas } from '../../../support/recording-canvas.js';
import { recordingPainter } from './fx-recorder.js';

const createCanvas = (width, height) => Object.assign(new RecordingCanvas(), { width, height });
const loaders = { createImage: () => new FakeImage(), createCanvas, baseUrl: '' };
const SHEETS = withEverySheet(loadFxSheets(loaders));
const ROAD = { enemySheets: loadEnemySprites(loaders) };
const SHAPES = FX_SPRITES.npReed.frames / 8;
const LURKER = { raiderKind: 'diver', x: 330, y: 192, direction: 1, time: 20, rise: null };

function drawn(draw) {
  const { painter, log } = recordingPainter();
  draw(painter);

  return log;
}

const images = (log, name) => log.filter((entry) => entry.includes(name));

describe('what is seen of a diver', () => {
  it('is his reed and bubbles until he comes, and nothing of himself', () => {
    expect(
      images(
        drawn((painter) => drawReed(painter, LURKER, SHEETS)),
        'reedTell',
      ),
    ).toHaveLength(1);
    expect(
      images(
        drawn((painter) => drawRisingDiver(painter, LURKER, SHEETS, ROAD)),
        'diver',
      ),
    ).toEqual([]);
  });

  it('is himself out of the water as he rises, cut off at its line, until he is ashore', () => {
    const rising = { ...LURKER, rise: { y: 180 } };
    const log = drawn((painter) => drawRisingDiver(painter, rising, SHEETS, ROAD));
    const [, top, , height] = log
      .find((entry) => entry.startsWith('rect('))
      .slice(5, -1)
      .split(',')
      .map(Number);

    expect(images(log, 'diver')).toHaveLength(1);
    expect(top + height).toBe(LURKER.y + 2);
    expect(
      images(
        drawn((painter) => drawReed(painter, rising, SHEETS)),
        'reedTell',
      ),
    ).toEqual([]);

    const ashore = { ...rising, raider: {} };
    expect(
      images(
        drawn((painter) => drawRisingDiver(painter, ashore, SHEETS, ROAD)),
        'diver',
      ),
    ).toEqual([]);
  });

  it('is never the same reed as the one next to it in the Cave', () => {
    const framesOfOneMake = FX_SPRITES.reedTell.frames / 3;
    const makeAt = (x) => {
      const log = drawn((painter) => drawReed(painter, { ...LURKER, x }, SHEETS));
      const [, left] = images(log, 'reedTell')[0].split(',');

      return Math.floor(Number(left) / FX_SPRITES.reedTell.frameWidth / framesOfOneMake);
    };

    expect(makeAt(6472)).not.toBe(makeAt(6560));
    expect(makeAt(7032)).not.toBe(makeAt(7128));
  });

  it('is a still reed at each spot of a wave to come, and no longer once it has', () => {
    const waves = [{ ambush: null }, { ambush: 'surface', spots: [330, 900] }];
    const scene = (waveIndex) => ({
      game: { terrain: floodedTerrain(-8), stage: { zoneIndex: 0, waveIndex }, tickCount: 0 },
      mission: { zones: [{ waves }] },
      sheets: SHEETS,
      cameraX: 100,
    });

    const seen = (waveIndex) =>
      images(
        drawn((painter) => drawReedsAhead(painter, scene(waveIndex))),
        'reedTell',
      ).length;
    expect([-1, 0, 1].map(seen)).toEqual([1, 1, 0]);
  });

  describe('on a road with reeds of its own', () => {
    const { frameWidth, frames } = FX_SPRITES.npReed;
    const shapesIn = (log) =>
      images(log, 'npReed').map((entry) =>
        Math.floor(Number(entry.split(',')[1]) / frameWidth / (frames / SHAPES)),
      );
    const waves = [330, 430].map((x) => ({ ambush: 'surface', spots: [x, x + 40] }));
    const mission = { zones: [{ waves }], reedLook: 'npReed' };

    it('is one reed in a basin until its wave is called, and another in the next', () => {
      const scene = {
        game: { terrain: floodedTerrain(-8), stage: { zoneIndex: 0, waveIndex: -1 }, tickCount: 0 },
        mission,
        sheets: SHEETS,
        cameraX: 100,
      };
      const log = drawn((painter) => drawReedsAhead(painter, scene));

      expect(shapesIn(log)).toEqual([0, 2 % SHAPES]);
    });

    it('comes up out of the water with its diver where none stood before', () => {
      const late = { ...LURKER, look: 'npReed', shape: 1, late: true };
      const heightAt = (time) => {
        const log = drawn((painter) => drawReed(painter, { ...late, time }, SHEETS));

        return Number(images(log, 'translate(')[0].slice(0, -1).split(',')[1]);
      };

      expect(heightAt(0)).toBeGreaterThan(heightAt(8));
      expect(heightAt(8)).toBeGreaterThan(heightAt(60));
      expect(heightAt(60)).toBe(heightAt(90));
    });
  });

  it('is the same reed when its diver stirs under it', () => {
    const stirred = { ...LURKER, look: 'npReed', shape: 1 };

    expect(
      images(
        drawn((painter) => drawReed(painter, stirred, SHEETS)),
        'npReed',
      ),
    ).toHaveLength(1);
  });
});
