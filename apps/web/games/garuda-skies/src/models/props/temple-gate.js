import { createMeshBuilder } from '../mesh-builder.js';
import { addPavilion, addWing } from './temple-gallery.js';
import { addHall, addStairs, addTerrace } from './temple-blocks.js';
import { frameAt, sidesOf } from './temple-kit.js';

export function buildWestGate() {
  const mesh = createMeshBuilder();
  addTerrace(mesh, { halfX: 17, halfZ: 124, low: -4, high: 4 });
  const west = sidesOf(0, 112)[1];
  addWing(mesh, west, { half: 112, low: 4, size: 1.1, bay: 9 });

  for (const deep of [-52, 0, 52]) {
    addPavilion(mesh, { x: 0, deep, low: 4, size: 1.3, long: 18, tiers: 0 });
  }

  for (const deep of [-108, 108]) {
    addPavilion(mesh, { x: 0, deep, low: 4, size: 1.1, long: 12, tiers: 2 });
  }

  const front = { half: 8, low: -1, high: 4, foot: 12, head: 0, bands: 4 };
  sidesOf(18, 124)
    .slice(0, 2)
    .forEach((side) => addStairs(mesh, side, front));

  return mesh.finish();
}

export function buildGateHouse() {
  const mesh = createMeshBuilder();
  addTerrace(mesh, { halfX: 14, halfZ: 22, low: -3, high: 2 });
  addPavilion(mesh, { x: 0, deep: 0, low: 2, size: 0.9, long: 13 });

  return mesh.finish();
}

export function buildTrioBase() {
  const mesh = createMeshBuilder();
  addTerrace(mesh, { halfX: 56, halfZ: 50, low: -3, high: 2, rim: 9 });
  addTerrace(mesh, { halfX: 20, halfZ: 38, low: 2, high: 6, x: -12 });
  const hall = { low: 6, wall: 8, roof: 5, half: 5 };
  addHall(mesh, frameAt({ east: true }), { ...hall, from: -4, upto: 30 });

  for (const deep of [-32, 32]) {
    const library = { low: 2, wall: 8, roof: 6, half: 5 };
    addHall(mesh, frameAt({ x: 36, deep, east: true }), { ...library, from: -10, upto: 10 });
  }

  for (const side of sidesOf(20, 38).slice(0, 1)) {
    const steps = { half: 5, low: 2, high: 6, foot: 4, head: -12, bands: 3 };
    addStairs(mesh, side, steps);
  }

  return mesh.finish();
}
