import { describe, expect, it } from 'vitest';
import { GROUND_Y, VIEW_HEIGHT, VIEW_WIDTH } from '../../../src/config.js';
import { BOAT_KINDS } from '../../../src/data/boats.js';
import { MOAT_SCENE } from '../../../src/data/backdrops/preah-khan-moat-scene.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { LILY_MOAT } from '../../../src/data/missions/specs/23-preah-khan-moat.js';
import { plateLeft } from '../../../src/render/scene/plate-picture.js';
import { sceneSpan } from '../../../src/render/scene/zone-scenes.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const ASSETS = new URL('../../../assets/backdrops/preah-khan/', import.meta.url);
const sizeOf = (name) => readPngAlpha(new URL(`${name}.png`, ASSETS));
const layerOf = (name) =>
  [...MOAT_SCENE.layers, ...MOAT_SCENE.fronts].find((layer) => layer.name === `moat/${name}`);
const rowsOf = ({ height }) => Array.from({ length: height }, (_, row) => row);

// the screen's first column of a layer, with the camera so far from the zone's left wall
const leftAt = ({ shiftX, parallax }, camera) => Math.round(shiftX - camera * parallax);

const road = MISSIONS.find(({ theme }) => theme === 'preahKhan');
const zone = road.zones.findIndex(({ scene }) => scene === 'moat');
const skyAt = (camera) =>
  plateLeft(MOAT_SCENE.plate, {
    span: sceneSpan(road, zone),
    cameraX: road.zones[zone].left + camera,
  });

// where a piece that is laid by its left edge lies: its first column, from the zone's left wall, and its first row
function placeOf(name, { height }) {
  const { left } = road.zones[zone];
  const piece = road.zones[zone].tiles.dress.find((one) => one.name === name);

  return { left: piece.x - left, top: groundAt(road.terrain, piece.x) - piece.raise - height };
}

const SKY = sizeOf(MOAT_SCENE.plate.name);
// nothing else in the evening is so light
const isSun = (column, row) => {
  const [red, green] = SKY.rgb(column, row);

  return red > 240 && green > 172;
};

// every pixel of the sun over the far wall, by its place on the screen
function sunAt(camera) {
  const left = skyAt(camera);
  const WALL_TOP = 103;
  const seen = [];
  for (let row = 0; row < WALL_TOP; row++) {
    for (let x = 0; x < VIEW_WIDTH; x++) {
      if (isSun(x - left, row)) {
        seen.push([x, row]);
      }
    }
  }

  return seen;
}

describe('the Lily Moat, as its numbers and its pictures say', () => {
  it('lays a whole stone over the end of the lake, where its near water thins out', () => {
    const end = layerOf('far-quay-foot');
    const stone = sizeOf(end.name);
    // the ripples before it reach this far back over the water
    const edge = LILY_MOAT.lake[1] - end.shiftX;

    const FADES_OVER = 16;
    const holes = rowsOf(stone).filter((row) =>
      Array.from({ length: FADES_OVER }, (_, x) => edge + x).some((x) => stone.alpha(x, row) < 255),
    );

    expect(end.parallax).toBe(1);
    expect(holes).toEqual([]);
  });

  it('lays the foot of the far quay on the very stones of it', () => {
    const end = layerOf('far-quay-foot');
    const [foot, whole] = [end.name, 'moat/far-quay-painted'].map(sizeOf);
    const { left, top } = placeOf('far-quay', whole);
    const before = left - end.shiftX;
    // the first ripples reach a little way in over the likeness, and it goes over into that of the steps at the other end
    const [FROM, TO] = [8, 160];
    const others = rowsOf(foot).filter((row) =>
      Array.from({ length: TO - FROM }, (_, i) => FROM + i).some(
        (x) => foot.colorKey(before + x, row) !== whole.colorKey(x, row + end.offsetY - top),
      ),
    );

    expect(before).toBeGreaterThanOrEqual(0);
    expect(others).toEqual([]);
  });

  it('has every column of the far quay begin on the row that he walks on', () => {
    const quay = sizeOf('moat/far-quay-painted');
    const { left, top } = placeOf('far-quay', quay);
    const off = Array.from({ length: quay.width }, (_, x) => x).filter((x) => {
      const first = rowsOf(quay).find((row) => quay.alpha(x, row) > 0);

      return top + first !== groundAt(road.terrain, road.zones[zone].left + left + x);
    });

    expect(left).toBe(LILY_MOAT.lake[1]);
    expect(off).toEqual([]);
  });

  // what stands past the zone's stretch is drawn from the next zone's list alone
  it('lays the court’s terrace where the court lays it', () => {
    const [ours, theirs] = [zone, zone + 1].map((index) =>
      road.zones[index].tiles.dress.find(({ name }) => name === 'terrace'),
    );

    expect(ours).toEqual(theirs);
  });

  it('stands the raiders’ jar on the flat top of the causeway’s last post', () => {
    const [offset, , rise] = LILY_MOAT.dress.find(([, name]) => name === 'stump-painted');
    const jar = LILY_MOAT.breakables.find(([at, kind]) => at === offset && kind === 'jar');
    const post = sizeOf('moat/stump-painted-0');
    const JAR_FOOT = 5;
    const under = Array.from({ length: JAR_FOOT * 2 }, (_, i) => post.width / 2 - JAR_FOOT + i);

    expect(jar[2] - rise).toBe(post.height);
    expect(under.filter((column) => post.alpha(column, 0) < 255)).toEqual([]);
  });
});

describe('the sun over the Lily Moat', () => {
  const CASTS_OFF = -29;
  // he is on the course of blocks of the far quay then, and the storm has not begun to come up
  const STANDS_IN_THE_GATE = 372;

  it('is hidden by the serpent’s hood as he casts off', () => {
    const serpent = layerOf('serpent');
    const stone = sizeOf(serpent.name);
    const left = leftAt(serpent, CASTS_OFF);
    const sun = sunAt(CASTS_OFF);
    const open = sun.filter(([x, row]) => !stone.alpha(x - left, row - serpent.offsetY));

    expect(sun.length).toBeGreaterThan(500);
    expect(open).toEqual([]);
  });

  it('stands free beside the serpent half way over', () => {
    const HALF_WAY = 84;
    const [serpent, bank] = [layerOf('serpent'), layerOf('far-bank')];
    const covered = sunAt(HALF_WAY).filter(([x, row]) =>
      [serpent, bank].some((layer) =>
        sizeOf(layer.name).alpha(x - leftAt(layer, HALF_WAY), row - layer.offsetY),
      ),
    );

    expect(covered).toEqual([]);
  });

  it('stands behind the last gate and in its open door as he is on the far quay', () => {
    const bank = layerOf('far-bank');
    const stone = sizeOf(bank.name);
    const left = leftAt(bank, STANDS_IN_THE_GATE);
    // the gate house on the far bank's own picture, and a row through its door
    const [GATE, DOOR_ROW] = [[420, 460], 105];
    const door = Array.from({ length: GATE[1] - GATE[0] }, (_, i) => GATE[0] + i).filter(
      (column) => !stone.alpha(column, DOOR_ROW - bank.offsetY),
    );
    const columns = sunAt(STANDS_IN_THE_GATE).map(([x]) => x);
    const middleOf = (from, to) => (from + to) / 2;
    const sun = middleOf(Math.min(...columns), Math.max(...columns));

    expect(door).toHaveLength(9);
    expect(Math.abs(left + middleOf(door[0], door.at(-1)) - sun)).toBeLessThanOrEqual(3);
    expect(MOAT_SCENE.later[0].turn[0]).toBeGreaterThan(STANDS_IN_THE_GATE);
  });

  it('takes its light off the water with it as the storm comes up', () => {
    expect(layerOf('sun-path').fadeOut).toEqual(MOAT_SCENE.later[0].turn);
  });

  it('is under the court’s storm, on the same spot of the sky, before the court’s own sky takes over', () => {
    const { plate, later } = MOAT_SCENE;
    // the middle of the screen is then where the court begins
    const COURT_COMES = 534;

    expect(later).toHaveLength(1);
    expect([later[0].parallax, later[0].shiftX]).toEqual([plate.parallax, plate.shiftX]);
    expect(later[0].turn[1]).toBeLessThan(COURT_COMES);
  });

  // Bug: its last pale rest stood right of the gate as the court's wall came in.
  it('is gone before it would stand free on the other side of the gate', () => {
    const { turn } = MOAT_SCENE.later[0];
    const bank = layerOf('far-bank');
    const GATE_ENDS = 460;
    const free = sunAt(turn[1]).filter(([x]) => x > leftAt(bank, turn[1]) + GATE_ENDS);
    const later = sunAt(turn[1] + 24).filter(([x]) => x > leftAt(bank, turn[1] + 24) + GATE_ENDS);

    expect(later.length).toBeGreaterThan(free.length);
    expect(turn[1]).toBeLessThan(480);
  });
});

describe('the far bank and the water of the Lily Moat', () => {
  // from where the last tower gives the view free to where the court's wall has closed it
  const WAY = [-216, -83, 84, 344, 520, 620];
  const BANDS = ['far-bank', 'water-mid', 'water-near'];

  it.each(BANDS)('reach from one edge of the screen to the other: %s', (name) => {
    const layer = layerOf(name);
    const { width } = sizeOf(layer.name);
    for (const camera of WAY) {
      const left = leftAt(layer, camera);
      expect(left).toBeLessThanOrEqual(0);
      expect(left + width).toBeGreaterThanOrEqual(Math.min(VIEW_WIDTH, layer.endsAt - camera));
    }
  });

  // Bug: a line of the sky opened between two bands as a hard blow drew the camera in.
  it('go on two rows under the next band, down to the screen’s foot', () => {
    const ends = BANDS.map((name) => layerOf(name).offsetY + sizeOf(`moat/${name}`).height);
    const LAP = 2;

    expect(ends).toEqual([
      layerOf('water-mid').offsetY + LAP,
      layerOf('water-near').offsetY + LAP,
      VIEW_HEIGHT,
    ]);
  });

  it('go by faster the nearer they are', () => {
    const speeds = BANDS.map((name) => layerOf(name).parallax);

    expect(speeds).toEqual([...speeds].sort((slower, faster) => slower - faster));
    expect(new Set(speeds).size).toBe(BANDS.length);
  });

  it.each(['water-mid', 'water-near'])('let nothing behind them through: %s', (name) => {
    const { width, height, alpha } = sizeOf(`moat/${name}`);
    const holes = Array.from({ length: width * height }, (_, i) => i).filter(
      (i) => alpha(i % width, Math.floor(i / width)) < 255,
    );

    expect(holes).toEqual([]);
  });

  // Bug: its flowers and one leaf on a stalk lay over the raft's deck as she went by.
  it('keeps the lotus before her under her last log', () => {
    const { topY, file } = BOAT_KINDS.ropeRaft;
    const raft = readPngAlpha(new URL(`../../sprites/boats/${file}`, ASSETS));
    const lowest = rowsOf(raft).findLast((row) =>
      Array.from({ length: raft.width }, (_, x) => raft.alpha(x, row)).some(Boolean),
    );
    const { offsetY, bob } = layerOf('lotus-front');

    expect(offsetY - bob).toBeGreaterThan(GROUND_Y - topY + lowest);
  });
});
