import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { VIEW_HEIGHT, VIEW_WIDTH } from '../../../src/config.js';
import { PHNOM_DA_HILL_SCENES as SCENES } from '../../../src/data/backdrops/phnom-da-scenes-hill.js';
import { pngSize } from '../../support/png-size.js';

const FOLDER = join(import.meta.dirname, '../../../assets/backdrops/phnom-da');
const sizeOf = ({ name }) => pngSize(join(FOLDER, `${name}.png`));

// a scene shows from the middle of the road before its zone to its zone's last screen; the cave,
// the terraces and the court are ridden to, so nobody sees them from the road
const ROAD_HALF = 150;
const LAST_SCREEN = 768;
const SEEN = {
  cut: { from: -ROAD_HALF - VIEW_WIDTH, to: LAST_SCREEN },
  cave: { from: 0, to: LAST_SCREEN },
  terraces: { from: 0, to: LAST_SCREEN },
  court: { from: 0, to: 0 },
};
// layers with no gap of their own from end to end: water, walls of rock
const WHOLE = [
  'cut-far',
  'cave-vault',
  'cave-shore',
  'terraces/plain',
  'terraces/near',
  'court-far',
];

const scenes = Object.entries(SCENES);
const plateLeft = ({ parallax, shiftX = 0 }, camera) =>
  Math.round((-ROAD_HALF - camera) * parallax) + shiftX;
const layerLeft = ({ parallax, shiftX }, camera) => Math.round(-camera * parallax + shiftX);

function expectCover(name, { left, right, camera }) {
  expect(left, `${name} at ${camera}`).toBeLessThanOrEqual(Math.max(0, -ROAD_HALF - camera));
  expect(right, `${name} at ${camera}`).toBeGreaterThanOrEqual(VIEW_WIDTH);
}

describe("the backdrops of Phnom Da's hill", () => {
  it.each(scenes)(
    'fill the screen behind the %s from its first camera to its last',
    (key, scene) => {
      const whole = scene.layers.filter(({ name }) => WHOLE.includes(name));
      for (const camera of [SEEN[key].from, 0, SEEN[key].to]) {
        const left = plateLeft(scene.plate, camera);
        expectCover(scene.plate.name, { left, right: left + sizeOf(scene.plate).width, camera });

        for (const layer of whole) {
          const start = layerLeft(layer, camera);
          expectCover(layer.name, { left: start, right: start + sizeOf(layer).width, camera });
        }
      }
    },
  );

  it('are one copy each, so nothing in them is met twice, but for the rain the wind drives by', () => {
    const repeated = scenes
      .flatMap(([, { layers, fronts }]) => [...layers, ...fronts])
      .filter(({ once, drift }) => !once && !drift);

    expect(repeated).toEqual([]);
  });

  it('are as tall as the screen, or set down on it', () => {
    for (const [, { layers, fronts }] of scenes) {
      for (const layer of [...layers, ...fronts]) {
        const foot = (layer.offsetY ?? 0) + sizeOf(layer).height;
        expect(foot, layer.name).toBeLessThanOrEqual(VIEW_HEIGHT);
      }
    }
  });

  it('pour the run-off in whole frames, inside its layer', () => {
    const near = SCENES.cut.layers.find(({ flow }) => flow);
    const sheet = sizeOf(near.flow);
    const frame = sheet.width / near.flow.frames;

    expect(Number.isInteger(frame)).toBe(true);
    expect(near.flow.x + frame).toBeLessThan(sizeOf(near).width);
    expect(near.flow.y + sheet.height).toBeLessThan(VIEW_HEIGHT);
  });
});
