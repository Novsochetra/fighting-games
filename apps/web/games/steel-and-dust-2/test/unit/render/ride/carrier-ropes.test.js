import { describe, expect, it } from 'vitest';
import { drawRidingCarrier } from '../../../../src/render/ride/riding-carrier.js';
import { rideLayout } from '../../../../src/render/ride/ride-layout.js';
import { createPainter } from '../../../../src/render/painter.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const piece = (name, width, height) => ({
  ready: true,
  image: { width, height, recordingId: () => name },
});
const ART = {
  carrier: { picture: piece('deck', 80, 40), rope: piece('rope', 6, 20), frames: [], ropes: [40] },
};
const RIDE = {
  ...{ kind: 'lift', time: 60, brace: 0, length: 200, carrier: { x: 100, width: 80 } },
  ...{ from: { floor: 150, cameraX: 0 }, to: { floor: 150, cameraX: 0 } },
};

function drawnOn({ ride = {}, ...hangs }) {
  const { context, log } = createRecordingContext(null);
  const riding = { ...RIDE, ...ride };
  const game = { missionIndex: 0, stage: { zoneIndex: 0 }, tickCount: 0 };
  const scene = { theme: 'phnomDa', backdrop: {}, game };
  const layout = rideLayout(riding, null);
  const hung = { scene, ride: riding, art: ART, layout, offsetY: 0, sway: 0, ...hangs };
  drawRidingCarrier(createPainter(context), hung);

  return log.filter((call) => call.startsWith('drawImage')).map((call) => call.slice(10, -1));
}

const leftsOf = (calls, name) =>
  calls.filter((call) => call.startsWith(name)).map((call) => Number(call.split(',')[5]));

describe('the ropes a deck hangs by on the way', () => {
  it('go aside with the deck, all of one piece, on every ride but one that swings', () => {
    const lefts = leftsOf(drawnOn({ sway: 6 }), 'rope');

    expect(lefts.length).toBeGreaterThan(3);
    expect(new Set(lefts)).toEqual(new Set([137]));
  });

  it('lean back to where they hang from as a deck swings under a blow', () => {
    const lefts = leftsOf(drawnOn({ sway: 6, ride: { swings: 1 } }), 'rope');

    expect(lefts[0]).toBe(137);
    expect(lefts.at(-1)).toBeLessThan(134);
  });
});

describe('a deck that tips', () => {
  it('is drawn in strips, each as far down as it is there', () => {
    const lowerAt = (x) => (x < 140 ? 2 : -2);
    const strips = drawnOn({ lowerAt }).filter((call) => call.startsWith('deck'));

    expect(strips).toHaveLength(40);
    expect(Number(strips[0].split(',')[6]) - Number(strips.at(-1).split(',')[6])).toBe(4);
  });

  it('is one picture while it lies level', () => {
    expect(drawnOn({}).filter((call) => call.startsWith('deck'))).toHaveLength(1);
  });
});
