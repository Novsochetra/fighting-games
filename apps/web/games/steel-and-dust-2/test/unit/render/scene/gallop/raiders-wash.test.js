import { describe, expect, it } from 'vitest';
import { createPainter } from '../../../../../src/render/painter.js';
import { drawRaidersWash } from '../../../../../src/render/scene/gallop/raiders-wash.js';
import { loadLakeSprites } from '../../../../../src/render/scene/lake-sprites.js';
import { withEverySheet } from '../../../../support/every-sheet.js';
import { FakeImage } from '../../../../support/fake-image.js';
import { gallopParts } from '../../../../support/gallop-game.js';
import { createRecordingContext } from '../../../../support/recording-canvas.js';

const sheets = withEverySheet(loadLakeSprites({ createImage: () => new FakeImage(), baseUrl: '' }));

function washOf({ speed = 2, ...boat }) {
  const { context, log } = createRecordingContext(null);
  const { gallop, raft } = gallopParts({ run: { speed } });
  const raider = { kind: 'npBuffaloRaft', x: raft.x - 60, y: 184, width: 86, speed: 2, ...boat };
  drawRaidersWash(createPainter(context), {
    ...{ boats: [raider], gallop, sheets },
    ...{ cameraX: raft.x - 76, tick: 0 },
  });

  return ['np-bow-wave', 'np-stern-foam'].map(
    (name) => log.filter((call) => call.includes(name)).length,
  );
}

describe("the foam at a raiders' raft", () => {
  it('is the painted wave at its bow and the painted foam at its stern', () => {
    expect(washOf({ state: 'docked' })).toEqual([1, 1]);
  });

  it('is none once the raft breaks up, nor beside a raft that lies still', () => {
    expect(washOf({ state: 'sinking' })).toEqual([0, 0]);
    expect(washOf({ state: 'docked', speed: 0 })).toEqual([0, 0]);
  });
});
