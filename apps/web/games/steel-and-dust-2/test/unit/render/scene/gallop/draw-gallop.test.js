import { describe, expect, it } from 'vitest';
import { BALAHA } from '../../../../../src/data/gallop-run.js';
import { createPainter } from '../../../../../src/render/painter.js';
import { drawGallop, onTheSwell } from '../../../../../src/render/scene/gallop/draw-gallop.js';
import { flowersOf, sagOf } from '../../../../../src/render/scene/gallop/garland.js';
import { drawHorseMirror } from '../../../../../src/render/scene/gallop/horse.js';
import { drawLeaving, drawPullers } from '../../../../../src/render/scene/gallop/pullers.js';
import { streaksOf } from '../../../../../src/render/scene/gallop/speed-water.js';
import { loadLakeSprites } from '../../../../../src/render/scene/lake-sprites.js';
import { withEverySheet } from '../../../../support/every-sheet.js';
import { FakeImage } from '../../../../support/fake-image.js';
import { gallopParts } from '../../../../support/gallop-game.js';
import { createRecordingContext } from '../../../../support/recording-canvas.js';

const sheets = withEverySheet(loadLakeSprites({ createImage: () => new FakeImage(), baseUrl: '' }));
const drawnOf = (log, name) => log.filter((call) => call.includes(name)).length;

function recordPullers({ boats, raiders = false, ...parts }) {
  const { context, log } = createRecordingContext(null);
  const { gallop, raft } = gallopParts(parts);
  const game = { gallop, boats: boats ?? [raft] };
  drawPullers(createPainter(context), {
    ...{ game, boats: game.boats, raiders, sheets },
    boatSheets: { ready: {}, images: {} },
    ...{ cameraX: raft.x - 40, tick: 0 },
  });

  return { log, raft };
}

function record(draw, parts) {
  const { context, log } = createRecordingContext(null);
  const { gallop, raft } = gallopParts(parts);
  draw(createPainter(context), { gallop, raft, sheets, cameraX: raft.x - 40, tick: 0 });

  return log;
}

const ahead = (raft) => ({ x: raft + 270, y: 196, facing: 1 });

describe('what goes before the boats on a rope', () => {
  it('is Balaha at his gallop, and his rope of marigolds', () => {
    const { lake } = gallopParts().gallop;
    const { log } = recordPullers({ mode: 'pulling', horse: ahead(lake.from) });

    expect(drawnOf(log, 'np-horse.png')).toBe(1);
    expect(drawnOf(log, 'np-marigolds')).toBeGreaterThan(20);
  });

  it('stands on its head in the lake, broken by the ripples, his rope a dull line without a flower', () => {
    const { lake } = gallopParts().gallop;
    const pulling = record(drawHorseMirror, { mode: 'pulling', horse: ahead(lake.from) });

    expect(drawnOf(pulling, 'np-horse-mirror')).toBeGreaterThan(5);
    expect(drawnOf(pulling, 'np-marigolds')).toBe(0);
    expect(pulling.filter((call) => call.includes('fillRect')).length).toBeGreaterThan(20);
    expect(record(drawHorseMirror, { mode: 'standing', horse: { y: 184 } })).toEqual([]);
  });

  it('is behind the road as he leaves, over a reflection of his own', () => {
    const { lake } = gallopParts().gallop;
    const horse = { x: lake.from + 90, y: BALAHA.leaves, facing: -1, clock: BALAHA.clears };
    const going = { mode: 'going', horse };
    const log = record(drawLeaving, going);

    expect(drawnOf(log, 'np-horse.png')).toBe(1);
    expect(drawnOf(log, 'np-horse-mirror')).toBeGreaterThan(5);
    expect(drawnOf(recordPullers(going).log, 'np-horse')).toBe(0);
  });

  it('is before the stones of the road till his hooves have left them', () => {
    const { lake } = gallopParts().gallop;
    const horse = { x: lake.from + 90, y: 184, facing: -1, clock: 0 };

    expect(drawnOf(record(drawLeaving, { mode: 'going', horse }), 'np-horse')).toBe(0);
    expect(drawnOf(recordPullers({ mode: 'going', horse }).log, 'np-horse.png')).toBe(1);
  });

  it('is nobody before he has come', () => {
    const { log } = recordPullers({ mode: 'near' });

    expect(drawnOf(log, 'np-horse')).toBe(0);
    expect(drawnOf(log, 'np-marigolds')).toBe(0);
  });

  it('leaves the rope trailing from the bow once he has slipped it', () => {
    const { log } = recordPullers({ mode: 'gone' });

    expect(drawnOf(log, 'np-horse')).toBe(0);
    expect(drawnOf(log, 'np-marigolds')).toBeGreaterThan(20);
  });

  it("is a buffalo before a raiders' raft, till it is let go", () => {
    const boat = { kind: 'npBuffaloRaft', raiders: [], side: -1, x: 1700, y: 178, width: 90 };
    const drawn = (extra, file = 'np-buffalo') =>
      drawnOf(recordPullers({ boats: [{ ...boat, ...extra }], raiders: true }).log, file);

    expect(drawn({ state: 'racing' })).toBe(1);
    expect(drawn({ state: 'racing' }, 'np-tow')).toBe(1);
    expect(drawn({ state: 'docked', freed: true })).toBe(0);
    expect(drawn({ state: 'docked', freed: true }, 'np-tow')).toBe(0);
    expect(drawn({ kind: 'npLogRaft' })).toBe(0);
  });
});

describe('the garland rope', () => {
  it('hangs deep when he is near and runs straight when he draws', () => {
    expect(sagOf(62)).toBeGreaterThan(sagOf(92) * 1.8);
  });

  it('is tied at both its ends, and dips in the water between them when slack', () => {
    const from = { x: 0, y: 163 };
    // the tick its swing is lowest at
    const low = 8;
    const slack = flowersOf({ from, to: { x: 62, y: 169 }, tick: low });
    const taut = flowersOf({ from, to: { x: 92, y: 169 }, tick: low });

    expect(slack[0]).toMatchObject(from);
    expect(slack[slack.length - 1]).toMatchObject({ x: 62, y: 169 });
    expect(slack.some(({ under }) => under)).toBe(true);
    expect(taut.some(({ under }) => under)).toBe(false);
  });
});

describe('the water of a gallop', () => {
  it('streaks by when they go fast, and is calm when they do not', () => {
    expect(streaksOf({ speed: 0, way: 10 })).toEqual([]);
    expect(streaksOf({ speed: 1, way: 10 })).toEqual([]);
    expect(streaksOf({ speed: 2, way: 10 }).length).toBeGreaterThan(4);
  });
});

describe('the planes of the Gallop', () => {
  it('draw nothing on a road without one', () => {
    const { context, log } = createRecordingContext(null);
    const painter = createPainter(context);
    const scene = { game: { gallop: null, boats: [], tickCount: 0 }, view: {}, cameraX: 0 };
    ['far', 'behind', 'front'].forEach((plane) => drawGallop(painter, scene, plane));

    expect(log).toEqual([]);
  });

  it('lift the fighters with the raft, and leave them be on still water', () => {
    const lifted = (bob) => {
      const { context, log } = createRecordingContext(null);
      const { gallop, raft } = gallopParts();
      const game = { gallop, boats: [{ ...raft, bob }] };
      onTheSwell(createPainter(context), game, () => log.push('fighters'));

      return log;
    };

    expect(lifted(0)).toEqual(['fighters']);
    expect(lifted(-0.5)).toEqual(['save()', 'translate(0,-0.5)', 'fighters', 'restore()']);
  });
});
