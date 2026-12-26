import { afterEach, describe, expect, it } from 'vitest';
import { openReleasedRoad, openWholeRoad } from '../../../src/data/missions/road.js';
import { createView } from '../../../src/render/create-view.js';
import { RecordingCanvas } from '../../support/recording-canvas.js';
import { TrackedImage } from '../../support/tracked-image.js';

const NEAK_PEAN_PATHS = /\/(np-|np[A-Z]|neak-pean|falseNaga|isleBreach|jadeSplash)/;

function askedAtStart() {
  const images = [];
  createView({
    context: new RecordingCanvas().getContext('2d'),
    createCanvas: (width, height) => Object.assign(new RecordingCanvas(), { width, height }),

    createImage() {
      const image = new TrackedImage();
      images.push(image);

      return image;
    },

    baseUrl: '',
  });

  return images.map(({ path }) => path);
}

// each sheet stays decoded for as long as the game is open: Neak Pean's are 13 MB of a phone's memory
describe('the sheets only Neak Pean draws', () => {
  afterEach(openWholeRoad);

  it('are asked for by no one whose road does not lead there', () => {
    openReleasedRoad(['phnomDa', 'bengMealea']);

    expect(askedAtStart().filter((path) => NEAK_PEAN_PATHS.test(path))).toEqual([]);
  });

  it('are asked for by whoever has it on the road, beside all the others', () => {
    openReleasedRoad(['phnomDa', 'bengMealea']);
    const others = askedAtStart();
    openReleasedRoad(['bengMealea', 'neakPean']);
    const asked = askedAtStart();

    expect(asked).toEqual(expect.arrayContaining(others));
    expect(
      asked.filter((path) => !others.includes(path)).every((path) => NEAK_PEAN_PATHS.test(path)),
    ).toBe(true);
    for (const sheet of ['lake/np-horse', 'boats/np-raft', 'fx/falseNagaBlow', 'fx/npKnife']) {
      expect(asked).toContain(`assets/sprites/${sheet}.png`);
    }
  });
});
