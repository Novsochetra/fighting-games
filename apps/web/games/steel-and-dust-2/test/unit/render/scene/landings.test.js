import { describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../../src/config.js';
import { LAKE_SPRITES } from '../../../../src/data/lake-sprites.js';
import { createPainter } from '../../../../src/render/painter.js';
import { drawLandings } from '../../../../src/render/scene/landings.js';
import { loadLakeSprites } from '../../../../src/render/scene/lake-sprites.js';
import { FakeImage } from '../../../support/fake-image.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const sheets = loadLakeSprites({ createImage: () => new FakeImage(), baseUrl: '' });
const halo = { ready: true, image: { width: 40, height: 40, recordingId: () => 'img(halo)' } };

function record(landings, cameraX = 0, tick = 0) {
  const { context, log } = createRecordingContext(null);
  drawLandings(createPainter(context), { landings, cameraX, sheets, tick, halo });

  return log;
}

describe('the landings drawn on the road', () => {
  it("lay a pier's deck end on its spot, its deck three rows above the road's level", () => {
    const log = record([{ kind: 'pierMarket', x: 400, y: GROUND_Y }]);
    const { anchorX, anchorY, frameWidth, frameHeight } = LAKE_SPRITES.pierMarket;

    expect(log).toContain(
      `drawImage(img(pier-market.png),0,0,${frameWidth},${frameHeight},${400 - anchorX},${GROUND_Y - anchorY},${frameWidth},${frameHeight})`,
    );
  });

  it('light every lamp the sprite has with the halo, added onto the paint', () => {
    const log = record([{ kind: 'poolRaft', x: 300, y: GROUND_Y }]);
    const halos = log.filter((call) => call.startsWith('drawImage(img(halo)'));

    expect(halos).toHaveLength(LAKE_SPRITES.poolRaft.lights.length);
    expect(log).toContain('globalCompositeOperation=lighter');
  });

  it("burn a flame on the forest pier's painted torch, at the spot the sprite gives", () => {
    const log = record([{ kind: 'pierForest', x: 400, y: GROUND_Y }]);
    const { anchorX, anchorY, flames } = LAKE_SPRITES.pierForest;
    const torch = LAKE_SPRITES.torch;
    const [flameX, flameY] = flames[0];

    expect(log).toContain(
      `drawImage(img(torch.png),0,0,${torch.frameWidth},${torch.frameHeight},${400 - anchorX + flameX - torch.anchorX},${GROUND_Y - anchorY + flameY - torch.anchorY},${torch.frameWidth},${torch.frameHeight})`,
    );
  });

  it('turn the torch flame now and then, so it licks', () => {
    const turned = [0, 9].map((tick) => {
      const log = record([{ kind: 'pierForest', x: 400, y: GROUND_Y }], 0, tick);
      const torch = log.findIndex((line) => line.startsWith('drawImage(img(torch.png)'));

      return log[torch - 1] === 'scale(-1,1)';
    });

    expect(turned).toEqual([false, true]);
  });

  it('skip a landing out of sight', () => {
    expect(record([{ kind: 'pierForest', x: 2000, y: GROUND_Y }], 0)).toEqual([]);
  });

  it('play the frames of a landing with a flame painted on it, one each period', () => {
    const { frameWidth, period } = LAKE_SPRITES.pdStageFar;
    const frames = [0, 1, 4].map((turn) => {
      const log = record([{ kind: 'pdStageFar', x: 40, y: GROUND_Y }], 0, turn * period);
      const draw = log.find((call) => call.startsWith('drawImage(img(pd-stage-far-lashed.png)'));

      return Number(draw.split(',')[1]) / frameWidth;
    });

    expect(frames).toEqual([0, 1, 0]);
  });
});
