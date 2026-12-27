import { describe, expect, it } from 'vitest';
import { VIEW_WIDTH } from '../../../src/config.js';
import { COURT_SCENE } from '../../../src/data/backdrops/preah-khan-court-scene.js';
import { GALLERY_SCENE } from '../../../src/data/backdrops/preah-khan-gallery-scene.js';
import { MOAT_SCENE } from '../../../src/data/backdrops/preah-khan-moat-scene.js';
import { WALL_SCENE } from '../../../src/data/backdrops/preah-khan-wall-scene.js';
import { MISSIONS, MISSION_SPECS } from '../../../src/data/missions/index.js';
import { plateLeft } from '../../../src/render/scene/plate-picture.js';
import { sceneSpan } from '../../../src/render/scene/zone-scenes.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { readPngAlpha } from '../../support/png-alpha.js';

// the camera's offset where that screen, approved at 283, begins to be seen as it is
const BEFORE_THE_SPLIT_TOWER = 263;

const picture = (name) =>
  readPngAlpha(new URL(`../../../assets/backdrops/preah-khan/${name}.png`, import.meta.url));
const rollingOf = ({ layers }) => layers.filter(({ flow }) => flow?.name.endsWith('-roll'));

describe('the clouds of Preah Khan', () => {
  // Bug: a bank of cloud that rolled before the sky had its heads turn some rows over where they were painted.
  it('lie on the skies themselves: no bank of its own rolls before one', () => {
    const banks = [WALL_SCENE, GALLERY_SCENE, MOAT_SCENE, COURT_SCENE].flatMap(rollingOf);

    expect(banks.map(({ name }) => name)).toEqual([]);
  });
});

describe('where the galleries’ storm ends', () => {
  const at = MISSIONS.findIndex(({ theme }) => theme === 'preahKhan');
  const { zones, terrain } = MISSIONS[at];
  const galleries = zones.find(({ label }) => label === 'The Fallen Galleries');

  // the last tower, by whichever zone's list lays it: its middle and its first row on the screen
  const [tower] = MISSION_SPECS[at].zones.flatMap(({ dress = [] }, i) =>
    dress
      .filter(([, name]) => name === 'last-tower')
      .map(([offset, , , lift = 0]) => ({ middle: zones[i].left + offset, lift })),
  );

  it('is behind the last tower, closed on both sides of that line from the top of the screen to the road', () => {
    const { width, height, alpha } = picture('gallery/last-tower');
    const line = galleries.left + GALLERY_SCENE.cutAt - tower.middle + width / 2;
    const road = groundAt(terrain, tower.middle);
    const top = road - tower.lift - height;
    const open = Array.from({ length: road }, (_, row) => row).filter(
      (row) => !alpha(line - 1, row - top) || !alpha(line, row - top),
    );

    expect(open).toEqual([]);
  });

  it('has two hours of one evening behind it, the second whole before the split tower is on the screen', () => {
    const { plate, later } = GALLERY_SCENE;
    const [evening] = later;
    const [begins, whole] = evening.turn;

    expect(later).toHaveLength(2);
    expect([evening.parallax, evening.shiftX]).toEqual([plate.parallax, plate.shiftX]);
    expect(begins).toBeGreaterThan(0);
    expect(whole).toBeLessThan(BEFORE_THE_SPLIT_TOWER);
  });

  // Bug: it was two evenings, a brown one before the tower and a green one past it.
  it('has the moat’s own evening before the tower as well, by the time one sees past it, and one sun behind it', () => {
    const { plate } = MOAT_SCENE;
    const last = GALLERY_SCENE.later.at(-1);
    const [, whole] = last.turn;
    const { width } = picture('gallery/last-tower');
    const left = (sky, index) =>
      plateLeft(sky, { span: sceneSpan(MISSIONS[at], index), cameraX: galleries.left + whole });
    const index = zones.indexOf(galleries);
    const court = GALLERY_SCENE.layers.at(-1);

    expect(last.name).toBe(plate.name);
    expect(Math.abs(left(last, index) - left(plate, index + 1))).toBeLessThanOrEqual(1);
    expect(galleries.left + whole + VIEW_WIDTH).toBeLessThan(tower.middle + width / 2 + 64);
    expect(court.fadeIn).toEqual(last.turn);
    expect(GALLERY_SCENE.poolTurn).toEqual(last.turn.map((camera) => camera + VIEW_WIDTH / 2));
  });

  it.each([GALLERY_SCENE.plate, ...GALLERY_SCENE.later].map((sky) => [sky.name, sky]))(
    'is wide enough for the whole road of the galleries: %s',
    (name, { parallax, shiftX }) => {
      const goesBy = GALLERY_SCENE.cutAt * parallax;

      expect(shiftX).toBeLessThanOrEqual(0);
      expect(picture(name).width + shiftX - goesBy).toBeGreaterThanOrEqual(VIEW_WIDTH);
    },
  );
});

describe('the storm over the moat and the court', () => {
  it('is one sky: the court’s own plate comes up over the moat’s evening, whole before the court takes over', () => {
    const { plate, later } = MOAT_SCENE;
    const [storm] = later;
    // the middle of the screen is then where the court's scene begins
    const COURT_TAKES_OVER = 534;

    expect(later).toHaveLength(1);
    expect(storm.name).toBe(COURT_SCENE.plate.name);
    expect([storm.parallax, storm.shiftX]).toEqual([plate.parallax, plate.shiftX]);
    expect(storm.turn[1]).toBeLessThan(COURT_TAKES_OVER);
  });

  // the drawn sheets of cloud that went over both skies made the painted storm a smear
  it('has nothing drawn over it, only streaks of the painting itself, and they part when he is calm', () => {
    const sheets = [MOAT_SCENE, COURT_SCENE]
      .flatMap(({ layers }) => layers)
      .filter(({ drift }) => drift)
      .map(({ name }) => name);

    expect(sheets).toEqual(['court/storm-streaks']);
    // the far wood stands in the calm sky itself (preah-khan-court-woods.test.js)
    expect(COURT_SCENE.daybreak.clears).toEqual([...sheets, 'court/far-wood']);
  });
});
