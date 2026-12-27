import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { VIEW_WIDTH } from '../../../src/config.js';
import { COURT_SCENE } from '../../../src/data/backdrops/preah-khan-court-scene.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const FOLDER = join(import.meta.dirname, '../../../assets/backdrops/preah-khan/court');
const picture = (name) => readPngAlpha(join(FOLDER, `${name}.png`));

const road = MISSIONS.find(({ theme }) => theme === 'preahKhan');
const court = road.zones.at(-1);

// a row of the screen under the edges of both woods, over the plinth, and the first column of the house beside the wall
const ROW = 138;
const HOUSE = 283;
// from the first camera that shows the hole to the locked one
const CAMERAS = Array.from({ length: 187 }, (_, i) => court.left - 186 + i);

const columnsOf = (first, past) => Array.from({ length: past - first }, (_, i) => first + i);

// the columns of the world at that row with no stone of the wall in them: those of its hole, and those beside its broken end
function openings() {
  const wall = court.tiles.dress.find(({ name }) => name === 'garuda-wall');
  const image = picture('garuda-wall');
  const left = wall.x - image.width / 2;
  const row = ROW - (groundAt(road.terrain, wall.x) - wall.raise - image.height);
  const isOpen = (x) => !image.alpha(x - left, row);
  const stones = columnsOf(left, left + image.width).filter((x) => !isOpen(x));
  const end = Math.max(...stones) + 1;

  return { hole: columnsOf(left, end).filter(isOpen), gap: columnsOf(end, court.left + HOUSE) };
}

function woodAt(name) {
  const { parallax, shiftX } = COURT_SCENE.layers.find((layer) => layer.name === `court/${name}`);
  const image = picture(name);

  return (x, camera) => {
    const column = Math.round(x - camera - shiftX + parallax * (camera - court.left));

    return column >= 0 && column < image.width && image.alpha(column, ROW) > 0;
  };
}

const seen = (columns, camera) => columns.filter((x) => x >= camera && x < camera + VIEW_WIDTH);
const bareSpots = (columns, wood) =>
  CAMERAS.flatMap((camera) => seen(columns, camera).filter((x) => !wood(x, camera)));

describe('the woods behind the Garuda Court', () => {
  it('has the far one at the foot of the hole all the way in', () => {
    const { hole } = openings();

    expect(hole.length).toBeGreaterThan(10);
    expect(bareSpots(hole, woodAt('far-wood'))).toEqual([]);
  });

  it('has the near one with its high tree beside the wall all the way in, and never in the hole', () => {
    const { hole, gap } = openings();
    const near = woodAt('far-fields');

    expect(bareSpots(gap, near)).toEqual([]);
    expect(bareSpots(hole, near)).toHaveLength(
      CAMERAS.reduce((sum, camera) => sum + seen(hole, camera).length, 0),
    );
  });

  // Bug: once Krut was calm no trees stood in the hole any more, and under the clear sky beside the wall they did.
  it('has them in one tone in the hole and beside the wall, once he is calm', () => {
    const { hole } = openings();
    const { plate, clears } = COURT_SCENE.daybreak;
    const [sky, near] = ['calm-evening', 'far-fields'].map(picture);
    const beside = near.rgb(near.width / 2, ROW);
    const differs = (color) => Math.max(...color.map((part, i) => Math.abs(part - beside[i])));

    expect(clears).toContain('court/far-wood');
    for (const x of hole) {
      expect(differs(sky.rgb(x - court.left - plate.shiftX, ROW))).toBeLessThan(16);
    }
  });
});
