import { describe, expect, it } from 'vitest';
import { SAMBOR_PREI_KUK_TOPPLES } from '../../../../src/data/backdrops/sambor-prei-kuk-topples.js';
import { layoutTerrain } from '../../../../src/data/missions/terrain.js';
import { createPainter } from '../../../../src/render/painter.js';
import { loadTopples } from '../../../../src/render/scene/topple-art.js';
import { drawTopples } from '../../../../src/render/scene/topples.js';
import { FakeImage } from '../../../support/fake-image.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const { pier } = SAMBOR_PREI_KUK_TOPPLES;
const { frame, frames } = pier.shore.over;
const bare = { ...pier, shore: { ...pier.shore, over: undefined } };
const topples = loadTopples(
  { createImage: () => new FakeImage(), baseUrl: '' },
  { folder: 'sambor-prei-kuk', topples: { pier, bare } },
);

// a ledge 20 wide, 32 over the water beside it: no room for a timber to lie down on
const ledge = [
  [0, 0],
  [330, 32],
  [350, 0],
];
const terrain = layoutTerrain([{ ground: ledge }], [{ left: 0, right: 1200 }], 1200);

function drawnAt(time, look = 'pier') {
  const { context, log } = createRecordingContext(null);
  const shores = [{ x: 340, y: 152, standing: false, time }];
  const place = { x: 300, y: 120, length: 128, direction: 1, deck: 'spPierBridge' };
  const topple = { ...place, look, state: 'standing', time: 0, shores };
  const game = { tickCount: 8, missionIndex: 0, terrain, topples: [topple] };
  drawTopples(createPainter(context), { game, topples, cameraX: 100 });

  return log.filter((line) => line.startsWith('drawImage(img(sp-pier-shore'));
}

const frameAt = (time) =>
  drawnAt(time)
    .filter((line) => line.includes('sp-pier-shore-over'))
    .map((line) => Number(line.split(',')[1]) / frame[0]);

describe('a timber with no room to lie on its ledge', () => {
  it('is seen going over the side, and stays where it came to rest', () => {
    expect(frameAt(4)).toEqual([]);
    expect(frameAt(9)).toEqual([0]);
    expect(frameAt(21)).toEqual([3]);
    expect(frameAt(9000)).toEqual([frames - 1]);
  });

  it('is drawn once as it goes, never lying on the ledge as well', () => {
    expect(drawnAt(4)).toHaveLength(1);
    expect(drawnAt(40)).toHaveLength(1);
  });

  it('just goes where its art shows no fall', () => {
    expect(drawnAt(40, 'bare')).toEqual([]);
  });
});
