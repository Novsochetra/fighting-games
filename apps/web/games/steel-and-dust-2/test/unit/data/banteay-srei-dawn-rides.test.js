import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { VIEW_HEIGHT } from '../../../src/config.js';
import { SD_HOIST } from '../../../src/data/backdrops/banteay-srei-dawn-hoist.js';
import { SD_WELL } from '../../../src/data/backdrops/banteay-srei-dawn-well.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { MOAT_EXIT_DRESS } from '../../../src/data/missions/specs/28-banteay-srei-dawn-exits.js';
import { PLATFORM_DRESS } from '../../../src/data/missions/specs/28-banteay-srei-dawn-platform-dress.js';
import { rideCameras, rideLayout } from '../../../src/render/ride/ride-layout.js';
import { floorAt } from '../../../src/sim/stage/ride.js';
import { pngSize } from '../../support/png-size.js';

const mission = MISSIONS.find((one) => one.theme === 'banteaySreiDawn');
const folder = fileURLToPath(
  new URL('../../../assets/backdrops/banteay-srei-dawn/', import.meta.url),
);
const sizeOf = (name) => pngSize(`${folder}${name}.png`);

const moat = mission.zones.find((zone) => zone.scene === 'moat');
const { exit } = moat;
const hall = mission.zones.find((zone) => zone.scene === 'hall');
const [wall] = SD_HOIST.shaft.layers;
const middleOf = (way) => way.x + way.width / 2;
const landsAt = (way) => floorAt(mission.terrain, middleOf(way) + way.shift);

const rideAt = (time, way = exit) => ({
  ...way,
  time,
  length: way.ride,
  from: {
    cameraX: way.fromCameraX,
    screenX: way.fromScreenX,
    floor: floorAt(mission.terrain, middleOf(way)),
  },
  to: {
    cameraX: way.toCameraX,
    screenX: way.toScreenX,
    floor: landsAt(way),
  },
});

const middle = middleOf(exit);

const wallTop = (time) =>
  rideLayout(rideAt(time), SD_HOIST).scroll - wall.from - sizeOf(wall.name).height;

describe('the hoist up the wall of Banteay Srei at dawn', () => {
  it('sets off from a wall whose foot stands where the Moat shows it', () => {
    const [across, picture, , over] = MOAT_EXIT_DRESS;
    const [cameraX] = rideCameras(rideAt(0), SD_HOIST);
    const onScreen = wall.x + exit.fromScreenX - exit.toScreenX;
    const foot = floorAt(mission.terrain, middle) - over;

    expect(moat.left + across - cameraX).toBe(onScreen);
    expect(wallTop(0) + sizeOf(wall.name).height).toBe(foot);
    expect(sizeOf(`dress/${picture}`).width).toBeGreaterThanOrEqual(
      moat.right - moat.left - across,
    );
  });

  it('ends as the last of the wall leaves the screen under the ground of the Courts', () => {
    expect(wallTop(exit.ride)).toBe(VIEW_HEIGHT);
    expect(floorAt(mission.terrain, middle + exit.shift) + SD_HOIST.kitCourses * 16).toBe(
      VIEW_HEIGHT,
    );
  });

  it('has turned after the heroes before the ground over the wall comes into sight', () => {
    const inSight = Array.from({ length: exit.ride }, (_, time) => time).find(
      (time) => wallTop(time) > 0,
    );
    const [, cameraX] = rideCameras(rideAt(inSight), SD_HOIST);

    expect(exit.toCameraX - cameraX).toBeLessThan(16);
  });
});

describe('the lift up the old well of Banteay Srei at dawn', () => {
  const [way] = SD_WELL.shaft.layers;
  const { height } = sizeOf(way.name);
  const lands = hall.exit.toScreenX + hall.exit.width / 2;
  const top = (time) => rideLayout(rideAt(time, hall.exit), SD_WELL).scroll - way.from - height;

  it('sets off with the ground it goes up through right over the hall', () => {
    expect(top(0) + height).toBe(0);
  });

  it('ends with the same well in the platform, so nothing jumps as the ride ends', () => {
    const [across, picture, , lift] = PLATFORM_DRESS.find(([, name]) => name === 'plat-well');
    const well = sizeOf(`dress/${picture}`);

    expect(top(hall.exit.ride)).toBe(landsAt(hall.exit));
    expect(well.height).toBe(-lift);
    expect(across + well.width / 2).toBe(lands);
  });

  it('hangs on its pulley, in the middle of the well', () => {
    const [across] = PLATFORM_DRESS.find(([, name]) => name === 'plat-gantry');

    expect(lands - across).toBe(70);
    expect(SD_WELL.carrier.ropes).toEqual([45]);
  });
});
