import { describe, expect, it } from 'vitest';
import { BOAT_DECK_Y } from '../../../../src/data/boats.js';
import { CROSSING } from '../../../../src/data/boats-banteay-chhmar.js';
import { createPainter } from '../../../../src/render/painter.js';
import { OARS, STROKE, oarFrame } from '../../../../src/render/scene/bc-boats/oars.js';
import { carvedShare, panelPlace } from '../../../../src/render/scene/bc-boats/panel.js';
import { drawGatePanel } from '../../../../src/render/scene/bc-boats/stone-boats.js';
import { drawBoats, loadBoatSprites } from '../../../../src/render/scene/boats.js';
import { FakeImage } from '../../../support/fake-image.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const sheets = loadBoatSprites({ createImage: () => new FakeImage(), baseUrl: '' });
const warBoat = {
  kind: 'bcWarBoat',
  x: 100,
  y: BOAT_DECK_Y,
  width: 192,
  mooring: 500,
  stage: 'crossing',
  time: 0,
};

function record(draw) {
  const { context, log } = createRecordingContext(null);
  draw(createPainter(context));

  return log;
}

const boats = (list, cameraX = 0) =>
  record((painter) => drawBoats(painter, { boats: list, cameraX, sheets, tick: 40 }));
const drawn = (log, file) => log.filter((call) => call.startsWith(`drawImage(img(${file})`)).length;

describe("the stone war boat's drawing", () => {
  it('loads its parts, which are no boats of their own', () => {
    for (const image of Object.values(sheets.parts)) {
      expect(image.width).toBeGreaterThan(0);
    }
  });

  it('draws the hull with its deck row on the deck, its canopy and every oar', () => {
    const log = boats([warBoat]);

    expect(log).toContain(`drawImage(img(bc-warboat.png),70,${BOAT_DECK_Y - 64})`);
    expect(drawn(log, 'bc-warboat-canopy.png')).toBe(1);
    expect(drawn(log, 'bc-warboat-oar.png')).toBe(OARS.count);
  });

  it('pulls its oars in a slow stroke, the other way backing water, and rests them moored', () => {
    const forward = [0, 1, 2].map((beat) => oarFrame(beat * STROKE.ticks, 0, 1));
    const back = [0, 1, 2].map((beat) => oarFrame(beat * STROKE.ticks, 0, -1));

    expect(forward).toEqual([0, 1, 2]);
    expect(back).toEqual([11, 10, 9]);
    expect(oarFrame(500, 3, 0)).toBe(STROKE.rest);
    expect((STROKE.frames * STROKE.ticks) / 60).toBeGreaterThan(1.2);
  });

  it('is not drawn while it waits out on the moat, or once it is carved', () => {
    for (const stage of ['waiting', 'carved']) {
      expect(drawn(boats([{ ...warBoat, stage, absent: true }]), 'bc-warboat.png')).toBe(0);
    }
  });

  it('goes to light as it turns to stone, over a panel that fills with its carving', () => {
    const boat = { ...warBoat, x: 500, stage: 'turning', absent: true, time: 60 };
    const log = boats([boat], 300);

    expect(drawn(log, 'bc-warboat.png')).toBe(1);
    expect(log.filter((call) => call.startsWith('fillRect(')).length).toBeGreaterThan(30);
    expect(carvedShare(boat)).toBeGreaterThan(0);
    expect(carvedShare({ ...boat, time: CROSSING.turnTicks })).toBe(1);
  });

  it('stands its panel by the water gate, hollow while it is out and carved when it is home', () => {
    const panel = (stage) =>
      record((painter) =>
        drawGatePanel(painter, {
          boats: [{ ...warBoat, stage }],
          sheets,
          tick: 0,
          cameraX: 400,
        }),
      );

    expect(panelPlace(warBoat).x + 212).toBe(warBoat.mooring + warBoat.width);
    expect(drawn(panel('crossing'), 'bc-warboat-panel.png')).toBe(1);
    expect(drawn(panel('crossing'), 'bc-warboat-home.png')).toBe(0);
    expect(drawn(panel('carved'), 'bc-warboat-home.png')).toBe(1);
  });
});

describe("the soldiers' boat's drawing", () => {
  const boat = {
    kind: 'bcSoldierBoat',
    x: 100,
    y: BOAT_DECK_Y - 28,
    width: 96,
    side: 1,
    raiders: [],
    state: 'docked',
    homes: [
      { x: 180, y: 0, state: 'empty' },
      { x: 150, y: 0, state: 'filling' },
      { x: 120, y: 0, state: 'asleep' },
    ],
  };

  it("carves a bust only in the niche whose soldier's light is home", () => {
    expect(drawn(boats([boat]), 'bc-soldierboat-bust.png')).toBe(1);
  });
});
