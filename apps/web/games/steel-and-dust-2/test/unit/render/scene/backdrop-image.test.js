import { describe, expect, it } from 'vitest';
import { loadBackdropImage } from '../../../../src/render/scene/backdrop-image.js';
import { createLateImages } from '../../../support/late-images.js';

const PICTURE = 'beng-mealea/pass-hall.png';

function loading() {
  const images = createLateImages();
  const piece = loadBackdropImage({ createImage: images.createImage, baseUrl: '' }, PICTURE);

  return { images, piece };
}

describe('a picture of the road the server drops', () => {
  it('is asked for again, and the road waits for it', () => {
    const { images, piece } = loading();
    images.failOnce();

    expect(piece.settled).toBe(false);
    expect(images.waiting()).toEqual([`assets/backdrops/${PICTURE}`]);

    images.loadAll();

    expect(piece).toMatchObject({ ready: true, settled: true });
  });

  it('is given up after a few tries, so a missing file holds nothing up', () => {
    const { images, piece } = loading();
    images.failAll();

    expect(images.waiting()).toEqual([]);
    expect(piece).toMatchObject({ ready: false, settled: true });
  });
});
