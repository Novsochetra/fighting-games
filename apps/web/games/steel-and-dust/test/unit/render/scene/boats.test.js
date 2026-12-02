import { describe, expect, it } from 'vitest';
import { BOAT_DECK_Y, BOAT_KINDS, LAKE, RAIDER_LANE } from '../../../../src/data/boats.js';
import { createPainter } from '../../../../src/render/painter.js';
import { drawBoats, loadBoatSprites } from '../../../../src/render/scene/boats.js';
import { FakeImage } from '../../../support/fake-image.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const sheets = loadBoatSprites({ createImage: () => new FakeImage(), baseUrl: '' });
const convoyBoat = { kind: 'longboat', x: 100, y: BOAT_DECK_Y, width: 168 };
const raiderBoat = {
  kind: 'speedboat',
  x: 200,
  y: BOAT_DECK_Y - RAIDER_LANE,
  width: 88,
  side: 1,
  raiders: [],
};

function record(boats, cameraX = 0) {
  const { context, log } = createRecordingContext(null);
  drawBoats(createPainter(context), { boats, cameraX, sheets, tick: 0 });

  return log;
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
});
