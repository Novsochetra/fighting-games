import { describe, expect, it } from 'vitest';
import { LAKE_SPRITES } from '../../../../src/data/lake-sprites.js';
import { drawLakeRaid } from '../../../../src/render/fx/lake-raid.js';
import { createPainter } from '../../../../src/render/painter.js';
import { loadLakeSprites } from '../../../../src/render/scene/lake-sprites.js';
import { createLakeRaid } from '../../../../src/sim/hazards/lake-raid.js';
import { FakeImage } from '../../../support/fake-image.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const sheets = loadLakeSprites({ createImage: () => new FakeImage(), baseUrl: '' });

function record(raid) {
  const { context, log } = createRecordingContext(null);
  drawLakeRaid(createPainter(context), {
    game: { lakeRaid: { ...createLakeRaid(), ...raid } },
    sheets,
  });

  return log;
}

const frames = (log, name) =>
  log
    .filter((line) => line.startsWith(`drawImage(img(${LAKE_SPRITES[name].file})`))
    .map((line) => Number(line.split(',')[1]) / LAKE_SPRITES[name].frameWidth);

describe('the raid over the fighters', () => {
  it('spins the rotor through its three frames', () => {
    const gyro = { x: 100, y: 70, direction: 1, state: 'flying' };
    const seen = [0, 2, 4, 6].map((time) => frames(record({ gyro: { ...gyro, time } }), 'gyro')[0]);

    expect(seen).toEqual([0, 1, 2, 0]);
  });

  it('shows the gyrocopter scorched once a blow has landed, and going down', () => {
    const gyro = { x: 100, y: 70, direction: 1, state: 'flying', time: 0 };

    expect(frames(record({ gyro: { ...gyro, hits: 0 } }), 'gyroHit')).toEqual([]);
    expect(frames(record({ gyro: { ...gyro, hits: 1 } }), 'gyroHit')).toHaveLength(1);
    expect(frames(record({ gyro: { ...gyro, hits: 0, state: 'downed' } }), 'gyroHit')).toHaveLength(
      1,
    );
  });

  it('turns the gyrocopter round when it flies to the left', () => {
    const log = record({ gyro: { x: 100, y: 70, direction: -1, state: 'flying', time: 0 } });

    expect(log).toContain('scale(-1,1)');
  });

  it('plays a blast through its frames, the flash quick and the smoke held', () => {
    const seen = [0, 3, 7, 13, 20, 27, 33].map(
      (time) => frames(record({ blasts: [{ x: 50, y: 184, time }] }), 'blast')[0],
    );

    expect(seen).toEqual([0, 1, 2, 3, 4, 5, 5]);
  });

  it("lights each bomb's fuse with a spark, so it shows against the night", () => {
    const log = record({ bombs: [{ x: 10, y: 100, vx: 0.5 }] });

    expect(log.filter((call) => call.startsWith('fillRect('))).toHaveLength(2);
  });

  it('draws every bomb in the air', () => {
    const bombs = [
      { x: 10, y: 100, vx: 0.5 },
      { x: 60, y: 140, vx: -3 },
    ];

    expect(frames(record({ bombs }), 'bomb')).toHaveLength(2);
  });
});
