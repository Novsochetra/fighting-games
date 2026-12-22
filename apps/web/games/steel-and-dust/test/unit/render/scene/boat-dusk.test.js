import { describe, expect, it } from 'vitest';
import { BOAT_DECK_Y, BOAT_KINDS } from '../../../../src/data/boats.js';
import { createPainter } from '../../../../src/render/painter.js';
import { duskShare } from '../../../../src/render/scene/boat-dusk.js';
import { drawBoats, loadBoatSprites } from '../../../../src/render/scene/boats.js';
import { FakeImage } from '../../../support/fake-image.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const { dusk } = BOAT_KINDS.pdFerry;
const [none, all] = dusk.toGo;
const MOORING = 1000;
const ferryWith = (toGo) => ({
  kind: 'pdFerry',
  x: MOORING - toGo,
  y: BOAT_DECK_Y,
  width: BOAT_KINDS.pdFerry.width,
  mooring: MOORING,
});

function record(boat) {
  const sheets = loadBoatSprites({ createImage: () => new FakeImage(), baseUrl: '' });
  const { context, log } = createRecordingContext(null);
  drawBoats(createPainter(context), { boats: [boat], cameraX: boat.x - 100, sheets, tick: 0 });

  return log.filter((call) => call.startsWith('drawImage(img(pd-ferry-'));
}

describe("a boat's picture in the storm", () => {
  it('comes on over the stretch it names, and stays', () => {
    expect(duskShare(ferryWith(none + 50))).toBe(0);
    expect(duskShare(ferryWith((none + all) / 2))).toBeCloseTo(0.5);
    expect(duskShare(ferryWith(0))).toBe(1);
  });

  it('is none for a boat that has none, or that makes for no mooring', () => {
    expect(duskShare({ kind: 'longboat', x: 0, mooring: 10 })).toBe(0);
    expect(duskShare({ kind: 'pdFerry', x: 0 })).toBe(0);
  });

  it('lies over her own, deck on deck', () => {
    const [own] = record(ferryWith(none + 50)).slice(-1);
    const calls = record(ferryWith(all));

    expect(own).toContain('pd-ferry-roofed.png');
    expect(calls.at(-1)).toBe(calls.at(-2).replace('roofed', 'dusk'));
    expect(BOAT_KINDS[dusk.kind]).toMatchObject({
      width: BOAT_KINDS.pdFerry.width,
      deckLeft: BOAT_KINDS.pdFerry.deckLeft,
      topY: BOAT_KINDS.pdFerry.topY,
    });
  });
});
