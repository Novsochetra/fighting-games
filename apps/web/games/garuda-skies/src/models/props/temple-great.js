import { createMeshBuilder } from '../mesh-builder.js';
import { addAllStairs, addGalleries } from './temple-gallery.js';
import { addHall, addTerrace } from './temple-blocks.js';
import { frameAt } from './temple-kit.js';

// The nine towers are props of their own, set on these floors (see
// `worldgen/recipes/angkor/great.js`).
export const FLOORS = { court: 7, second: 25, summit: 74, crown: 81 };
const OUTER = { halfX: 206, halfZ: 186 };
export const SECOND = { halfX: 126, halfZ: 112 };
export const SUMMIT = { half: 50 };

function addCloister(mesh) {
  const hall = { low: FLOORS.court, wall: 11, roof: 6 };

  for (const deep of [-26, 0, 26]) {
    addHall(mesh, frameAt({ deep, east: true }), {
      ...hall,
      from: -204,
      upto: -134,
      half: deep ? 4.6 : 5.8,
      gables: false,
    });
  }

  for (const x of [-182, -160]) {
    addHall(mesh, frameAt({ x }), { ...hall, from: -30, upto: 30, half: 4.4 });
  }
}

export function buildGreatGallery() {
  const mesh = createMeshBuilder();
  addGalleries(mesh, { ...OUTER, low: FLOORS.court, size: 1.2, bay: 10.4, gates: [-46, 0, 46] });

  return mesh.finish();
}

export function buildGreatCourt() {
  const mesh = createMeshBuilder();
  addTerrace(mesh, { halfX: 228, halfZ: 208, low: -4, high: 3.4, rim: 10 });
  addTerrace(mesh, { halfX: 222, halfZ: 202, low: 3.4, high: FLOORS.court, rim: 16 });
  addTerrace(mesh, { halfX: 22, halfZ: 34, low: -4, high: 5, x: -244 });
  addAllStairs(mesh, {
    halfX: 222,
    halfZ: 202,
    half: 8,
    low: -1,
    high: FLOORS.court,
    foot: 17,
    head: 0,
    bands: 4,
  });
  addCloister(mesh);

  for (const deep of [-128, 128]) {
    const library = { low: FLOORS.court, wall: 12, roof: 8, half: 7 };
    addHall(mesh, frameAt({ x: -168, deep, east: true }), { ...library, from: -20, upto: 20 });
  }

  return mesh.finish();
}

function addSummit(mesh) {
  const { second, summit, crown } = FLOORS;
  const steps = [
    [82, 6],
    [74, 5],
    [67, 4],
  ];
  const tall = (summit - second) / steps.length;

  steps.forEach(([half, lean], i) => {
    const low = second + tall * i;
    addTerrace(mesh, { halfX: half, halfZ: half, low, high: low + tall, lean });
  });
  addAllStairs(mesh, {
    halfX: 62,
    halfZ: 62,
    places: [-44, 0, 44],
    half: 5.4,
    low: second,
    high: summit,
    foot: 25,
    head: 0,
    bands: 9,
  });

  const { half } = SUMMIT;
  addGalleries(mesh, {
    halfX: half,
    halfZ: half,
    low: summit,
    size: 0.62,
    bay: 8.4,
    corners: false,
  });
  for (const east of [false, true]) {
    const nave = { half: 4, low: summit, wall: 8, roof: 5 };
    addHall(mesh, frameAt({ east }), { ...nave, from: -half, upto: half, gables: false });
  }

  addTerrace(mesh, { halfX: 27, halfZ: 27, low: summit, high: crown, lean: 2 });
}

export function buildGreatHeart() {
  const mesh = createMeshBuilder();
  const { court, second } = FLOORS;
  const middle = (court + second) / 2 - 2;
  addTerrace(mesh, { halfX: 144, halfZ: 130, low: court, high: middle, lean: 2, rim: 9 });
  addTerrace(mesh, { halfX: 139, halfZ: 125, low: middle, high: second, lean: 2, rim: 16 });
  addAllStairs(mesh, {
    halfX: 139,
    halfZ: 125,
    half: 7,
    low: court,
    high: second,
    foot: 22,
    head: 0,
    bands: 6,
  });
  addGalleries(mesh, { ...SECOND, low: second, size: 0.86, bay: 9.4, corners: false });
  addSummit(mesh);

  return mesh.finish();
}
