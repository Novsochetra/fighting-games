import { describe, expect, it } from 'vitest';
import { VIEW_HEIGHT } from '../../../src/config.js';
import { KOH_RONG_RIDES } from '../../../src/data/backdrops/koh-rong-rides.js';

const { shaft } = KOH_RONG_RIDES.lampLift;
const travel = VIEW_HEIGHT + shaft.height;
const GROTTO_HEIGHT = 384;

const layerFoot = ({ from = 0, parallax = 1, rows }, height, scroll) =>
  VIEW_HEIGHT - Math.round(scroll * parallax) + from + (rows ?? height);
const coveTop = (scroll) => travel - scroll;
const grotto = shaft.layers.find((layer) => layer.name === 'shaft-grotto');

describe("the lamp lift's way down onto the Cove", () => {
  it('lets the Cove rise with the lift under the grotto, not stand still behind it', () => {
    expect(shaft.arrivalSky).toBeGreaterThan(0);
    expect(shaft.revealArrival).toBeUndefined();
  });

  it("stands the grotto's foot on the Cove's top row all the way, so the lip never lies over it", () => {
    for (const scroll of [0, 600, 832, 900, 1000, travel]) {
      expect(layerFoot(grotto, GROTTO_HEIGHT, scroll)).toBe(coveTop(scroll));
    }
  });

  it('ends as the last rock leaves the top of the screen', () => {
    expect(layerFoot(grotto, GROTTO_HEIGHT, travel)).toBe(0);
  });

  it("ends the wall, the rock behind and the sides over the grotto's lip at every point of the ride", () => {
    const heights = {
      'shaft-back': 832,
      'shaft-rock': 832,
      'shaft-side-l': 560,
      'shaft-side-r': 560,
    };
    const LIP = 48;

    for (let scroll = 0; scroll <= travel; scroll += 8) {
      const lip = layerFoot(grotto, GROTTO_HEIGHT, scroll) - LIP;
      for (const [name, height] of Object.entries(heights)) {
        const layer = shaft.layers.find((each) => each.name === name);

        expect(layerFoot(layer, height, scroll)).toBeLessThanOrEqual(lip);
      }
    }
  });
});
