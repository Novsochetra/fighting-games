import { describe, expect, it } from 'vitest';
import { frameCount, frameWidthOf } from '../../../src/data/hero-sprites.js';
import { heroById } from '../../../src/data/heroes.js';
import { readPngAlpha } from '../../support/png-alpha.js';

// Bug: the Angkor Warrior stood, walked and ran with empty hands. His own weapon was his fists, so
// every strip was drawn from its fists row, without the dav, though his card and his ultimate hold it
const ANGKOR = heroById('angkor');
const MOVEMENT_STRIPS = ['idle', 'walk', 'run', 'jump', 'land', 'dash'];
// the dav's gold glows in at least this many pixels of a frame; without it, under a dozen do (his
// armlets and the gold of his sash)
const DAV_GLOW = 40;
const GAME = new URL('../../../', import.meta.url);
const frameWidth = frameWidthOf(ANGKOR);

function hueOf(red, green, blue) {
  const most = Math.max(red, green, blue);
  const spread = most - Math.min(red, green, blue);

  if (!spread) {
    return 0;
  }

  if (most === red) {
    return (((green - blue) / spread) * 60 + 360) % 360;
  }

  return most === green ? ((blue - red) / spread + 2) * 60 : ((red - green) / spread + 4) * 60;
}

// bright and pale, or bright and yellower than his skin, as the bake finds his blade
function glows([red, green, blue]) {
  const most = Math.max(red, green, blue);
  const saturation = most ? ((most - Math.min(red, green, blue)) * 255) / most : 0;

  return most > 215 && (saturation < 150 || hueOf(red, green, blue) > 40);
}

function frameGlow(image, frame) {
  let glow = 0;

  for (let y = 0; y < image.height; y++) {
    for (let x = frame * frameWidth; x < (frame + 1) * frameWidth; x++) {
      glow += image.alpha(x, y) > 0 && glows(image.rgb(x, y)) ? 1 : 0;
    }
  }

  return glow;
}

function stripGlow(strip) {
  const image = readPngAlpha(new URL(`${ANGKOR.directory}hero_${strip}.png`, GAME));

  return Array.from({ length: frameCount(strip, 'angkor') }, (_, frame) => ({
    frame,
    glow: frameGlow(image, frame),
  }));
}

describe('the Angkor Warrior', () => {
  it.each(MOVEMENT_STRIPS)('holds his dav in every %s frame', (strip) => {
    const bare = stripGlow(strip).filter(({ glow }) => glow < DAV_GLOW);

    expect(bare).toEqual([]);
  });
});
