import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { bareStrips, coverShakenEdges } from '../../../src/render/shake-edges.js';

const indexOf = (theme) => MISSIONS.findIndex((mission) => mission.theme === theme);
const gameOf = (theme, camera = {}) => ({
  mode: 'play',
  missionIndex: indexOf(theme),
  camera: { shakeTime: 0, shakeAmount: 0, kickX: 0, kickY: 0, ...camera },
});

function copiesOf(game, shake) {
  let taken = null;
  const spare = {
    getContext: () => ({
      drawImage: (image, ...places) => {
        expect(image).toBe('screen');
        expect(places.slice(4)).toEqual([0, 0, ...places.slice(2, 4)]);
        taken = places.slice(0, 4);
      },
    }),
  };
  const view = { edgeCopy: null, loaders: { createCanvas: () => spare } };

  let turn = null;
  const copies = [];
  const context = {
    canvas: 'screen',

    save: () => {},

    restore: () => {},

    setTransform: (...args) => (turn = args),

    drawImage: (image, ...places) => {
      const [, , width, height] = places;
      const [scaleX, , , scaleY, shiftX, shiftY] = turn;
      const left = Math.min(shiftX, scaleX * width + shiftX);
      const top = Math.min(shiftY, scaleY * height + shiftY);

      const landed = [left, top, width, height];
      copies.push([taken, landed]);
    },
  };
  coverShakenEdges(context, { game, view, shake });

  return copies;
}

describe('the edges of a shaken frame', () => {
  it('are bare on the sides the picture moved away from', () => {
    const game = gameOf('samborPreiKuk');

    expect(bareStrips(game, { x: 3, y: -2 })).toEqual({ left: 3, right: 0, top: 0, bottom: 2 });
  });

  it('may be bare on every side on a ride, whose parts each shake on their own', () => {
    const shaken = gameOf('samborPreiKuk', { shakeTime: 4, shakeAmount: 2.4, kickX: -1.6 });

    expect(bareStrips(shaken, null)).toEqual({ left: 5, right: 5, top: 3, bottom: 3 });
    expect(bareStrips({ ...shaken, mode: 'pause' }, null)).toMatchObject({ left: 2, top: 0 });
  });

  it('are covered with the picture beside them, not one pixel of it stretched', () => {
    const game = gameOf('samborPreiKuk');

    expect(copiesOf(game, { x: 3, y: 2 })).toEqual([
      [
        [6, 0, 6, 432],
        [0, 0, 6, 432],
      ],
      [
        [0, 4, 768, 4],
        [0, 0, 768, 4],
      ],
    ]);
    expect(copiesOf(game, { x: -3, y: -2 })).toEqual([
      [
        [756, 0, 6, 432],
        [762, 0, 6, 432],
      ],
      [
        [0, 424, 768, 4],
        [0, 428, 768, 4],
      ],
    ]);
  });

  it('are left alone on a still frame, and in a mission that does not ask', () => {
    expect(copiesOf(gameOf('samborPreiKuk'), { x: 0, y: 0 })).toEqual([]);
    expect(copiesOf(gameOf('kohKer'), { x: 3, y: 2 })).toEqual([]);
  });
});
