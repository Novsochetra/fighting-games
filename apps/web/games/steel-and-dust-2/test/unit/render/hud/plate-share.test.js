import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { drawClearingBox, plateShare } from '../../../../src/render/hud/plate-share.js';

const BOX = { x: 165, y: 30, width: 54, height: 16 };
const LOUD = MISSIONS.findIndex(({ outlinedWords }) => outlinedWords);
const PLAIN = MISSIONS.findIndex(({ outlinedWords }) => !outlinedWords);

const shareWith = (man, missionIndex = LOUD) =>
  plateShare({ missionIndex, camera: { x: 1000 }, fighters: [man] }, BOX);

describe('a plate under the clock', () => {
  it('shows whole with nobody near it', () => {
    expect(shareWith({ x: 1192, y: 184 })).toBe(1);
    expect(shareWith({ x: 1100, y: 60 })).toBe(1);
  });

  it('clears for a man who is thrown up behind it, bit by bit as he comes', () => {
    const shares = [94, 91, 88, 80].map((y) => shareWith({ x: 1192, y }));

    expect(shares).toEqual([...shares].sort((one, other) => other - one));
    expect(shares.at(-1)).toBeCloseTo(0.3);
  });

  it('stays as it is on the roads played before', () => {
    expect(shareWith({ x: 1192, y: 70 }, PLAIN)).toBe(1);
  });
});

describe('the lives and the purse', () => {
  const alphasWith = (man, missionIndex = LOUD) => {
    const alphas = [];
    const painter = {
      alpha: (share) => alphas.push(share),
      context: { save() {}, translate() {}, restore() {} },
    };
    const game = { missionIndex, camera: { x: 1000 }, fighters: [man] };
    drawClearingBox(painter, game, { key: 'lives', box: BOX, ready: true, draw() {} });

    return alphas;
  };

  it('clear for him too, and are whole again for what is drawn next', () => {
    const [share, after] = alphasWith({ x: 1192, y: 80 });

    expect([share, after]).toEqual([expect.closeTo(0.3), 1]);
  });

  it('are drawn as before with nobody there', () => {
    expect(alphasWith({ x: 1192, y: 184 })).toEqual([]);
    expect(alphasWith({ x: 1192, y: 80 }, PLAIN)).toEqual([]);
  });
});
