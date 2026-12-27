import { describe, expect, it } from 'vitest';
import { FX_COLORS } from '../../../../src/art/fx-colors.js';
import {
  BOAT_DECK_Y,
  BOAT_KINDS,
  LAKE,
  RAIDER_LANE,
  downOf,
  wreckOf,
} from '../../../../src/data/boats.js';
import { washNamed } from '../../../../src/data/lake-washes.js';
import { createPainter } from '../../../../src/render/painter.js';
import { drawBoats, loadBoatSprites } from '../../../../src/render/scene/boats.js';
import { withEverySheet } from '../../../support/every-sheet.js';
import { FakeImage } from '../../../support/fake-image.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';
import { boundsOf, drawnRects } from '../fx/fx-recorder.js';

const sheets = withEverySheet(loadBoatSprites({ createImage: () => new FakeImage(), baseUrl: '' }));
const convoyBoat = { kind: 'longboat', x: 100, y: BOAT_DECK_Y, width: 168 };
const raiderBoat = {
  kind: 'speedboat',
  x: 200,
  y: BOAT_DECK_Y - RAIDER_LANE,
  width: 88,
  side: 1,
  raiders: [],
};

function record(boats, cameraX = 0, wash = undefined) {
  const { context, log } = createRecordingContext(null);
  drawBoats(createPainter(context), { boats, cameraX, sheets, tick: 0, wash });

  return log;
}

function foamRunLengths(log) {
  const columns = log.flatMap((call) => {
    const pixel = call.match(/^fillRect\((-?\d+),\d+,1,1\)$/);

    return pixel ? [Number(pixel[1])] : [];
  });
  const starts = columns.filter((x) => !columns.includes(x - 1));

  return starts.map((start) => {
    let end = start;
    while (columns.includes(end)) {
      end += 1;
    }

    return end - start;
  });
}

const firstDraw = (log, file) => log.findIndex((call) => call.startsWith(`drawImage(img(${file})`));

describe('the boats on the lake', () => {
  it('load a sprite for every kind of boat', () => {
    for (const kind of Object.keys(BOAT_KINDS)) {
      expect(sheets.ready[kind], kind).toBe(true);
      expect(sheets.images[kind].width, kind).toBeGreaterThan(BOAT_KINDS[kind].width);
    }
  });

  it("draw a deck's sprite with its deck row on the deck, and the raiders' boats behind the convoy", () => {
    const log = record([convoyBoat, raiderBoat]);
    const { deckLeft, topY } = BOAT_KINDS.longboat;

    expect(log).toContain(`drawImage(img(longboat.png),${100 - deckLeft},${BOAT_DECK_Y - topY})`);
    expect(firstDraw(log, 'speedboat.png')).toBeLessThan(firstDraw(log, 'longboat.png'));
  });

  it("turn round a raiders' boat that comes in from the right, and only that one", () => {
    expect(record([raiderBoat])).toContain('scale(-1,1)');
    expect(record([{ ...raiderBoat, side: -1 }])).not.toContain('scale(-1,1)');
  });

  it('lap a towed raft in uneven runs of foam, and an engine boat in even dashes', () => {
    const [raft, longboat] = ['spRaft', 'longboat'].map((kind) =>
      foamRunLengths(record([{ ...convoyBoat, kind }])),
    );

    expect(new Set(raft.slice(1, -1)).size).toBeGreaterThan(2);
    expect(new Set(longboat.slice(1, -1))).toEqual(new Set([3]));
  });

  it('mirror each hull faintly under its waterline, a lane boat higher up, with foam along it', () => {
    const log = record([convoyBoat, raiderBoat]);
    const lane = LAKE.swell - RAIDER_LANE;

    expect(log.some((call) => call.startsWith(`rect(`) && call.includes(`,${LAKE.swell},`))).toBe(
      true,
    );
    expect(log.some((call) => call.startsWith(`rect(`) && call.includes(`,${lane},`))).toBe(true);
    expect(log).toContain('globalAlpha=0.28');
    expect(log.filter((call) => call.startsWith('fillRect(')).length).toBeGreaterThan(20);
  });

  it("draw a zone's own raiders' boat, and its own wreck as it goes down", () => {
    const canoe = { ...raiderBoat, kind: 'spCanoe' };
    const manned = { ...canoe, raiders: [{}] };
    manned.raiders[0].aboard = manned;

    expect(firstDraw(record([manned]), 'sp-canoe.png')).toBeGreaterThan(-1);
    expect(firstDraw(record([canoe]), 'sp-canoe-empty.png')).toBeGreaterThan(-1);
    expect(
      firstDraw(record([{ ...canoe, state: 'sinking', sink: 8 }]), 'sp-canoe-wreck.png'),
    ).toBeGreaterThan(-1);
  });

  it('mirror no hull that is itself seen under water one sees into, only one in the lane beyond', () => {
    const jade = washNamed('jade');
    const mirrored = (boats) => record(boats, 0, jade).includes('globalAlpha=0.28');

    expect(mirrored([convoyBoat])).toBe(false);
    expect(mirrored([raiderBoat])).toBe(true);
  });

  it('cut off at its waterline the raft that comes up far beyond the clear water, and only that one', () => {
    const jade = washNamed('jade');
    const far = { ...raiderBoat, kind: 'npLogRaft', side: -1, width: 86, y: BOAT_DECK_Y - 20 };
    const near = { ...far, kind: 'npBuffaloRaft' };
    const cutsOf = (boat) => record([boat], 0, jade).filter((call) => call === 'clip()').length;

    expect(cutsOf(far)).toBe(cutsOf(near) + 1);
  });

  it('draw nothing for boats off screen', () => {
    expect(record([convoyBoat], 2000)).toEqual([]);
  });

  it('draw a sinking engine boat as its wreck, lowered and cut off at the waterline', () => {
    const sinking = { ...raiderBoat, state: 'sinking', sink: 12 };
    const log = record([sinking]);
    const wreck = log.findIndex((call) => call.startsWith('drawImage(img(speedboat-wreck.png)'));

    expect(wreck).toBeGreaterThan(-1);
    expect(log.slice(0, wreck)).toContain('clip()');
    expect(log.some((call) => call.startsWith('drawImage(img(speedboat.png)'))).toBe(false);
  });

  it('draw a boat painted finer than the road at its size on the road, and only that one with a size', () => {
    const raft = { kind: 'npRaft', x: 100, y: BOAT_DECK_Y, width: 192 };
    const { deckLeft, topY } = BOAT_KINDS.npRaft;
    const { width, height } = sheets.images.npRaft;

    expect(record([raft])).toContain(
      `drawImage(img(np-raft.png),${100 - deckLeft},${BOAT_DECK_Y - topY},${width / 2},${height / 2})`,
    );
  });

  it('show a raft that breaks with its back broken first, then as its wreck', () => {
    const raft = { ...raiderBoat, kind: 'npBuffaloRaft', width: 90, side: -1, state: 'sinking' };
    const shown = (sink) =>
      record([{ ...raft, sink }]).find((call) => call.startsWith('drawImage(img(np-'));

    expect(shown(1)).toContain('np-buffalo-raft-break.png');
    expect(shown(12)).toContain('np-buffalo-raft-wreck.png');
  });
});

describe('the foam round a hull', () => {
  const foamOf = (boat, name) => {
    const wash = washNamed(name);

    return drawnRects(record([boat], 0, wash)).filter(
      ({ color }) => color === FX_COLORS[wash.foam],
    );
  };
  const boatOf = (kind) => ({ ...raiderBoat, kind, width: BOAT_KINDS[kind].width, side: -1 });
  const hullOf = (kind) => {
    const { deckLeft, frames = 1 } = BOAT_KINDS[kind];
    const left = raiderBoat.x - deckLeft;

    return { left, right: left + sheets.images[kind].width / frames };
  };

  it.each([
    ['clear', 'speedboat', 'sinking', wreckOf],
    ['silt', 'pdPunt', 'sinking', wreckOf],
    ['silt', 'pdPunt', 'foundering', downOf],
  ])(
    'on %s water breaks past both ends of a %s only once she is %s',
    (wash, kind, state, pictureOf) => {
      const afloat = boundsOf(foamOf(boatOf(kind), wash));
      expect(afloat.left).toBeGreaterThanOrEqual(hullOf(kind).left);
      expect(afloat.right).toBeLessThanOrEqual(hullOf(kind).right);

      const down = boundsOf(foamOf({ ...boatOf(kind), state, sink: 12 }, wash));
      expect(down.left).toBeLessThan(hullOf(pictureOf(kind)).left);
      expect(down.right).toBeGreaterThan(hullOf(pictureOf(kind)).right);
    },
  );

  it('is drops over a hull going down in clear water, and level strokes in silt', () => {
    const longest = (kind, wash) =>
      Math.max(...foamOf({ ...boatOf(kind), state: 'sinking' }, wash).map(({ width }) => width));

    expect(longest('speedboat', 'clear')).toBe(1);
    expect(longest('pdPunt', 'silt')).toBeGreaterThan(4);
  });

  it('is none over a canoe going down, which threw none up on its way in', () => {
    expect(foamOf({ ...boatOf('spCanoe'), state: 'sinking', sink: 12 }, 'teal')).toEqual([]);
  });
});
