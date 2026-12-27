import { describe, expect, it } from 'vitest';
import { drawPassingDevils } from '../../../../src/render/scene/ambient/far-devils.js';
import { picturesOf, pictureRecorder } from '../../../support/picture-recorder.js';

const FRAMES = Array.from({ length: 16 }, (_, i) => `devil-far-${i}`);
const sprites = picturesOf(Object.fromEntries(FRAMES.map((name) => [name, [18, 40]])));

describe('a dust devil that goes by where the road says', () => {
  const passing = { y: 124, camera: [300, 500], screen: [110, 10] };

  function pass(cameraX, tick = 0) {
    const { painter, drawn } = pictureRecorder();
    drawPassingDevils(painter, { devils: [passing], tick, cameraX, sprites });

    return drawn;
  }

  it('is there only while the camera is on its stretch', () => {
    expect(pass(299)).toEqual([]);
    expect(pass(501)).toEqual([]);
    expect(pass(400)).toHaveLength(1);
  });

  it('crosses the screen as the camera crosses the stretch, whenever that is', () => {
    const middle = ({ x, width }) => x + width / 2;
    const [first, last] = [pass(301, 77)[0], pass(499, 4000)[0]];

    expect(Math.abs(middle(first) - 110)).toBeLessThan(6);
    expect(Math.abs(middle(last) - 10)).toBeLessThan(6);
    expect(first.y + first.height).toBe(124);
  });

  it('stands on its row, turning through its eight frames, and is never seen through', () => {
    const seen = Array.from({ length: 8 }, (_, i) => pass(400, 200 + 7 * i)[0]);

    expect(new Set(seen.map(({ name }) => name)).size).toBe(8);
    expect(new Set(seen.map(({ y, height, alpha }) => `${y + height} ${alpha}`))).toEqual(
      new Set(['124 1']),
    );
  });

  it('is raised by the first frames of its strip and let go by the last', () => {
    const [rising, turning, going] = [302, 400, 498].map((cameraX) => pass(cameraX)[0].name);

    expect(FRAMES.slice(0, 4)).toContain(rising);
    expect(FRAMES.slice(4, 12)).toContain(turning);
    expect(FRAMES.slice(12)).toContain(going);
  });
});
