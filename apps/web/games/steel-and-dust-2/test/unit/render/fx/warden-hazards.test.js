import { describe, expect, it } from 'vitest';
import { loadFxSheets } from '../../../../src/render/fx/fx-sheets.js';
import { drawChainHook } from '../../../../src/render/fx/warden-hazards.js';
import { createFighter } from '../../../../src/sim/fighters/create-fighter.js';
import { FakeImage } from '../../../support/fake-image.js';
import { recordingPainter } from './fx-recorder.js';

const sheets = loadFxSheets({
  createImage: () => new FakeImage(),
  createCanvas: null,
  baseUrl: '',
});

function stripsOf(kind) {
  const { painter, log } = recordingPainter();
  const owner = createFighter('enemy', kind, 200, 184);
  drawChainHook(painter, { owner, x: 120, y: 160, state: 'out' }, sheets);
  const images = log.filter((call) => call.startsWith('drawImage('));

  return new Set(images.map((call) => call.match(/img\((\w+)\.png\)/)[1]));
}

describe('a hook thrown at a hero', () => {
  it("is the Warden Ox's on its chain, and the Rope Hauler's own on his rope", () => {
    expect(stripsOf('brute')).toEqual(new Set(['chain', 'hook']));
    expect(stripsOf('hauler')).toEqual(new Set(['rope', 'grapple']));
  });
});
