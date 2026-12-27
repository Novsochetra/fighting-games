import { describe, expect, it } from 'vitest';
import { RENDER_SCALE, VIEW_HEIGHT, VIEW_WIDTH } from '../../../src/config.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { createCameraTransform } from '../../../src/render/camera-transform.js';

const kohKer = MISSIONS.find((mission) => mission.theme === 'kohKer');
const sambor = MISSIONS.find((mission) => mission.theme === 'samborPreiKuk');
const preahKhan = MISSIONS.find((mission) => mission.zoomOnScreen);

function kickedGame(missionIndex) {
  const camera = {
    shakeTime: 0,
    shakeAmount: 0,
    kickX: 3,
    kickY: 2,
    zoom: { time: 0, duration: 1, x: 0, y: 0, amount: 0 },
  };

  return { mode: 'play', missionIndex, camera };
}

function transformOf(game, shaken) {
  let set = null;
  const context = { setTransform: (...args) => (set = args) };

  createCameraTransform(context, game)(-100, shaken);

  return set;
}

// where a world point lands on the screen, in game pixels
const land = ([scaleX, , , scaleY, shiftX, shiftY], [x, y]) => [
  (scaleX * x + shiftX) / RENDER_SCALE,
  (scaleY * y + shiftY) / RENDER_SCALE,
];

describe('the camera on a frame punched in', () => {
  it('can move a layer by the shake without stretching it, so what is filled in code keeps whole pixels', () => {
    const game = kickedGame(MISSIONS.indexOf(sambor));
    game.camera.zoom = { time: 5, duration: 9, x: 120, y: 90, amount: 0.06 };
    let set = null;
    const context = { setTransform: (...args) => (set = args) };

    createCameraTransform(context, game).whole(-100);

    expect(set).toEqual([2, 0, 0, 2, RENDER_SCALE * -97, RENDER_SCALE * 2]);
  });

  // Bug: Krut struck down while he was past the end of the court left a strip of sky beside wall and floor.
  it.each([-90, VIEW_WIDTH + 90])('leaves no edge bare round a blow off the screen, at %i', (x) => {
    const game = kickedGame(MISSIONS.indexOf(preahKhan));
    const zoom = { time: 9, duration: 9, x, y: 90, amount: 0.06 };
    Object.assign(game.camera, { kickX: 0, kickY: 0, zoom });

    const set = transformOf(game, true);

    expect(land(set, [100, 0])[0]).toBeLessThanOrEqual(0);
    expect(land(set, [100 + VIEW_WIDTH, 0])[0]).toBeGreaterThanOrEqual(VIEW_WIDTH);
  });
});

describe('the camera on a shaken frame', () => {
  it('moves the shaken layers by the shake, the still ones not at all', () => {
    const game = kickedGame(0);

    expect(transformOf(game, true)).toEqual([2, 0, 0, 2, RENDER_SCALE * -97, RENDER_SCALE * 2]);
    expect(transformOf(game, false)).toEqual([2, 0, 0, 2, RENDER_SCALE * -100, 0]);
  });

  it("widens a mission's shaken layers by the shake if it asks, so no edge of the screen is bare", () => {
    expect(MISSIONS[0].shakeOverscan).toBeUndefined();

    const set = transformOf(kickedGame(kohKer.index), true);
    const [left, top] = land(set, [100, 0]);
    const [right, bottom] = land(set, [100 + VIEW_WIDTH, VIEW_HEIGHT]);

    expect(left).toBeLessThanOrEqual(0.1);
    expect(top).toBeLessThanOrEqual(0.1);
    expect(right).toBeGreaterThanOrEqual(VIEW_WIDTH);
    expect(bottom).toBeGreaterThanOrEqual(VIEW_HEIGHT);
    expect(transformOf(kickedGame(kohKer.index), false)).toEqual(transformOf(kickedGame(0), false));
  });

  // Bug: a blow to the up and left left the sky bare along the last row and column, as the shake was stretched as well.
  it.each([
    [-6, -6],
    [6, 6],
    [-6, 6],
  ])(
    'covers the whole screen, to the part of a pixel, if it asks for the exact shake: %i, %i',
    (kickX, kickY) => {
      const game = kickedGame(MISSIONS.indexOf(preahKhan));
      Object.assign(game.camera, { kickX, kickY });

      const set = transformOf(game, true);
      const [left, top] = land(set, [100, 0]);
      const [right, bottom] = land(set, [100 + VIEW_WIDTH, VIEW_HEIGHT]);

      expect(left).toBeLessThanOrEqual(1e-9);
      expect(top).toBeLessThanOrEqual(1e-9);
      expect(right).toBeGreaterThanOrEqual(VIEW_WIDTH - 1e-9);
      expect(bottom).toBeGreaterThanOrEqual(VIEW_HEIGHT - 1e-9);
    },
  );

  it("stretches nothing in a mission that has its shaken screen's edges covered instead", () => {
    expect(transformOf(kickedGame(sambor.index), true)).toEqual(transformOf(kickedGame(0), true));
  });
});
