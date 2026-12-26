import { describe, expect, it } from 'vitest';
import { AP_COLORS } from '../../../src/art/ap-colors.js';
import {
  casting,
  paintRecoloured,
  recolourPixels,
  recolouring,
} from '../../../src/render/fighters/recolour.js';
import { createTintCache, tintedFrame } from '../../../src/render/fighters/tint.js';
import { RecordingCanvas } from '../../support/recording-canvas.js';

const luminance = (hex) =>
  [0.3, 0.59, 0.11].reduce(
    (sum, share, i) => sum + share * parseInt(hex.slice(1 + i * 2, 3 + i * 2), 16),
    0,
  );

const TEST = recolouring('test', [['#102030', '#0a0b0c']]);
const sheet = { recordingId: () => 'img(ap.png)' };
const frame = (own) => ({ image: sheet, key: 'ap', sx: 8, sy: 4, width: 6, height: 5, ...own });

describe('a picture in other inks', () => {
  it('changes only the inks it names, and nothing that is clear', () => {
    const data = new Uint8ClampedArray([
      ...[0x10, 0x20, 0x30, 255],
      ...[0x10, 0x20, 0x31, 255],
      ...[0x10, 0x20, 0x30, 0],
    ]);
    recolourPixels(data, TEST);
    expect([...data]).toEqual([
      ...[0x0a, 0x0b, 0x0c, 255],
      ...[0x10, 0x20, 0x31, 255],
      ...[0x10, 0x20, 0x30, 0],
    ]);
  });

  it('is read off the frame alone and put back where it was', () => {
    const canvas = new RecordingCanvas();
    paintRecoloured(canvas, frame({ recolour: TEST }));
    expect(canvas.recording.log.slice(-3)).toEqual([
      'drawImage(img(ap.png),8,4,6,5,0,0,6,5)',
      'getImageData(0,0,6,5)',
      'putImageData([object Object],0,0)',
    ]);
  });

  it('is painted once and kept apart from the tints of the same frame', () => {
    const cache = createTintCache(() => new RecordingCanvas());
    const jade = tintedFrame(cache, frame({ recolour: TEST }));
    expect(tintedFrame(cache, frame({ recolour: TEST }))).toBe(jade);
    expect(tintedFrame(cache, frame({ color: '#ffffff' }))).not.toBe(jade);
  });
});

describe('a body cast in metal', () => {
  const GOLD = ['#302010', '#806020', '#fff0c0'];

  it('turns its darkest inks to the darkest of the metal and its lightest to the lightest', () => {
    const data = new Uint8ClampedArray([
      ...[0, 0, 0, 255],
      ...[128, 128, 128, 255],
      ...[255, 255, 255, 255],
      ...[255, 255, 255, 0],
    ]);
    recolourPixels(data, casting('gold', GOLD));
    expect([...data]).toEqual([
      ...[0x30, 0x20, 0x10, 255],
      ...[0x80, 0x60, 0x20, 255],
      ...[0xff, 0xf0, 0xc0, 255],
      ...[255, 255, 255, 0],
    ]);
  });
});

// a blend over the whole of her brought her hair to the color of the court and her skin to a gray green
describe('her inks in the second half', () => {
  // the last of them is the edge of her face
  const hair = AP_COLORS.turnedInks.slice(0, -1);

  it('sink in the shade and stay as light where she shines', () => {
    const steps = hair.map(([from, to]) => luminance(to) - luminance(from));
    expect(Math.max(...steps.slice(0, 5))).toBeLessThan(0);
    expect(steps[steps.length - 1]).toBeGreaterThanOrEqual(0);
  });

  it('keep the order of her hair from dark to light', () => {
    const tones = hair.map(([, to]) => luminance(to));
    expect([...tones].sort((one, other) => one - other)).toEqual(tones);
  });
});
