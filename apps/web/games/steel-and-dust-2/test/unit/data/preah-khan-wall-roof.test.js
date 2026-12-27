import { describe, expect, it } from 'vitest';
import { VIEW_HEIGHT, VIEW_WIDTH } from '../../../src/config.js';
import { WALL_RIDES } from '../../../src/data/backdrops/preah-khan-wall-rides.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { WALL_RIGHT } from '../../../src/data/missions/specs/23-preah-khan-wall-right.js';
import { groundAt } from '../../../src/data/missions/terrain.js';
import { STREWN } from '../../../src/data/stone-breaks.js';
import { strikesOf } from '../../../src/render/ride/stone-strikes.js';
import { chunkAt } from '../../../src/render/scene/breaking/chunk-paths.js';
import { readPngAlpha } from '../../support/png-alpha.js';

// so many columns of the roof's picture lie on the wall before the hole
const ON_THE_WALL = 9;
// under this light a pixel is a joint, not stone
const DARK = 60;
// the row the heroes stand on up there, and the row the tower's picture ends on, behind their stones
const ROOF_FLOOR = 104;
const TOWER_ENDS = 112;
// the hole's left edge, an offset of the zone
const HOLE = 1068;
// so long after it struck a piece lies still
const AT_REST = 600;

const { breaks } = WALL_RIDES.pkFall;
const pictureOf = (file) =>
  readPngAlpha(new URL(`../../../assets/backdrops/preah-khan/${file}.png`, import.meta.url));
const roofs = breaks.frames.map(pictureOf);
const [whole] = roofs;
const lightOf = ([red, green, blue]) => red * 0.3 + green * 0.59 + blue * 0.11;

const topOf = (picture, x) => {
  const rows = Array.from({ length: picture.height }, (_, y) => y);

  return rows.find((y) => picture.alpha(x, y) > 0);
};

const { terrain, zones } = MISSIONS.find(({ theme }) => theme === 'preahKhan');
const { exit } = zones.find(({ label }) => label === 'The Outer Wall');

function strikesInTheHall() {
  const ride = {
    ...{ kind: exit.kind, time: 0, length: exit.ride, brace: exit.brace, midFloor: exit.midFloor },
    from: { cameraX: exit.fromCameraX, screenX: exit.fromScreenX, floor: ROOF_FLOOR },
    to: { cameraX: exit.toCameraX, screenX: exit.toScreenX, floor: exit.midFloor },
  };
  const travel = VIEW_HEIGHT + WALL_RIDES.pkFall.shaft.height;

  return strikesOf(breaks.stones.each, { ride, travel, terrain });
}

describe('the roof that falls at the end of the Outer Wall', () => {
  it('has birds with their feet on the top of the ruined tower before it', () => {
    const tower = pictureOf('wall/painted-tower');
    const [offset] = WALL_RIGHT.under.find(([, name]) => name === 'painted-tower');
    const left = offset - tower.width / 2 - HOLE;
    const firstRow = TOWER_ENDS - tower.height;

    for (const [x, y] of breaks.birds.at) {
      for (const foot of [x - 1, x, x + 1]) {
        expect(firstRow + topOf(tower, foot - left), `${foot}`).toBe(ROOF_FLOOR + y);
      }
    }
  });

  // Bug: they sat past the hole, where the screen ends, and nobody ever saw them.
  it('has its birds in the picture as the camera rests before the fall', () => {
    for (const [x, y] of breaks.birds.at) {
      const bird = pictureOf(breaks.birds.frames[0]);
      const left = exit.fromScreenX + x - bird.width / 2;

      expect(left).toBeGreaterThanOrEqual(0);
      expect(left + bird.width).toBeLessThanOrEqual(VIEW_WIDTH);
      expect(ROOF_FLOOR + y - bird.height).toBeGreaterThanOrEqual(0);
    }
  });

  it('lets its sand run out of the joints between its slabs', () => {
    const inTheSlabs = breaks.rise + 9;

    for (const joint of breaks.joints) {
      const lights = [-1, 0, 1].map((step) =>
        lightOf(whole.rgb(ON_THE_WALL + joint + step, inTheSlabs)),
      );

      expect(Math.min(...lights), `${joint}`).toBeLessThan(DARK);
    }
  });

  it('sinks deeper under him in every picture, and never at its two ends', () => {
    const middle = Math.floor(whole.width / 2);
    const tops = roofs.map((picture) => topOf(picture, middle));

    expect(tops).toEqual([...tops].sort((one, other) => one - other));
    expect(tops.at(-1) - tops[0]).toBeGreaterThanOrEqual(3);
    for (const x of [2, whole.width - 3]) {
      expect(new Set(roofs.map((picture) => topOf(picture, x))).size).toBe(1);
    }
  });

  // the lip goes up with the road and the shaft comes after it: a row between them would show the sky
  it('has a broken floor that is closed down to the row the shaft begins on, and open from there', () => {
    const lip = pictureOf(breaks.lip.name);
    const shaftBegins = VIEW_HEIGHT - (ROOF_FLOOR + breaks.lip.drop);
    const middle = Math.floor(lip.width / 2);

    expect(lip.alpha(middle, shaftBegins - 1)).toBe(255);
    expect(lip.alpha(middle, shaftBegins)).toBe(0);
  });

  // Bug: a piece lay half behind the hall's outer wall, and the dust of the crumbs hid him as he landed.
  it('leaves every piece of its stones on the floor of the hall, clear of its outer wall', () => {
    const strikes = strikesInTheHall();

    expect(strikes).toHaveLength(breaks.stones.each.length);
    for (const { stone, x } of strikes) {
      for (const chunk of STREWN[stone.leaves].chunks) {
        const rests = chunkAt(chunk, { age: AT_REST, drop: -chunk.foot }).dx;

        for (const across of [chunk.dx, rests]) {
          expect(groundAt(terrain, x + across), `row ${stone.row}, ${across}`).toBeGreaterThan(0);
        }

        expect(x + rests - exit.toCameraX, `row ${stone.row}`).toBeGreaterThan(breaks.stones.wall);
      }
    }
  });

  it('has the smallest of them strike no dust out of the floor', () => {
    expect(STREWN.crumb.dust).toBeUndefined();
    expect(STREWN.petal.dust).toBeDefined();
  });
});
