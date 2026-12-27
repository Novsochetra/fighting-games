import { describe, expect, it } from 'vitest';
import { frameCount, frameWidthOf, HERO_SPRITES } from '../../../src/data/hero-sprites.js';
import { HEROES } from '../../../src/data/heroes.js';
import { readPngAlpha } from '../../support/png-alpha.js';

// Bug: some of the Angkor Warrior's effects ran off their frame and were drawn cut straight across:
// the rising dragon's arc at the top, the thrust's blade and its glint at the right, the meteor
// slash's arc at the bottom. A frame may touch its edges with a few pixels at most, a spear's butt on
// the ground or the last specks of a fading arc
const MOST_ON_AN_EDGE = 3;
const GAME = new URL('../../../', import.meta.url);
const ANGKOR = HEROES.find(({ id }) => id === 'angkor');
const frameWidth = frameWidthOf(ANGKOR);
const STRIPS = [...Object.keys(HERO_SPRITES.frames), ...ANGKOR.ownStrips];

function onEdges(image, left) {
  const filled = (x, y) => (image.alpha(left + x, y) > 0 ? 1 : 0);
  const edges = { top: 0, bottom: 0, left: 0, right: 0 };
  for (let x = 0; x < frameWidth; x++) {
    edges.top += filled(x, 0);
    edges.bottom += filled(x, image.height - 1);
  }

  for (let y = 0; y < image.height; y++) {
    edges.left += filled(0, y);
    edges.right += filled(frameWidth - 1, y);
  }

  return edges;
}

function cutFrames(strip) {
  const image = readPngAlpha(new URL(`${ANGKOR.directory}hero_${strip}.png`, GAME));
  const frames = Array.from({ length: frameCount(strip, 'angkor') }, (_, frame) => ({
    frame,
    edges: onEdges(image, frame * frameWidth),
  }));

  return frames.filter(({ edges }) => Object.values(edges).some((most) => most > MOST_ON_AN_EDGE));
}

describe("the Angkor Warrior's frames", () => {
  it.each(STRIPS)('keep every %s effect inside its frame', (strip) => {
    expect(cutFrames(strip)).toEqual([]);
  });
});
