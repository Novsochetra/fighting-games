import { TILE } from '../../../config.js';
import { mix, smooth } from '../../../lib/scalar.js';
import { fractal, noise, ridges } from '../../noise.js';
import { fallNear, shapeFall } from './falls.js';
import { farmland, inside, sitesNear } from './places.js';
import { riverGap } from './rivers.js';
import { shapeSite } from './sites.js';

const RANGE = { middle: 0.905, reach: 0.078 };
const POOL = -6;

function rangeAt(mapX, mapY) {
  const gap = Math.abs(mapY - RANGE.middle);
  const near = 1 - Math.min(gap, 1 - gap) / RANGE.reach;
  if (near < -0.6) {
    return 0;
  }

  const frayed = near + fractal(mapX, mapY, { period: 8, octaves: 3, salt: 67 }) * 1.1;
  const mass = smooth(-0.05, 0.75, frayed);

  return mass * (190 + ridges(mapX, mapY, { period: 9, octaves: 4, salt: 131 }) * 620);
}

export function outline(mapX, mapY) {
  const plain = 9 + fractal(mapX, mapY, { period: 7, octaves: 3, salt: 29 }) * 9;
  const hills = smooth(0.12, 0.42, fractal(mapX, mapY, { period: 6, octaves: 3, salt: 171 }));

  return plain + hills * 62 + rangeAt(mapX, mapY);
}

function inSteps(height, mapX, mapY) {
  const shift = fractal(mapX, mapY, { period: 12, octaves: 2, salt: 611 }) * 70;
  const shelf = (height + shift) / 105;
  const floor = Math.floor(shelf);
  const stepped = (floor + smooth(0.3, 0.72, shelf - floor)) * 105 - shift;

  return mix(height, stepped, smooth(60, 150, height) * 0.86);
}

function openLand(mapX, mapY, height) {
  const rolling = fractal(mapX, mapY, { period: 28, octaves: 3, salt: 7 });
  const rugged = smooth(80, 300, height);
  const craggy = rugged > 0 ? ridges(mapX, mapY, { period: 44, octaves: 3, salt: 201 }) - 0.35 : 0;
  const rough = height + rolling * mix(7, 34, rugged) + craggy * rugged * 80;

  return Math.max(rugged > 0 ? inSteps(rough, mapX, mapY) : rough, 3.5);
}

const isPool = (x, deep, mapX, mapY) =>
  noise(mapX * 38, mapY * 38, 38, 555) > 0.57 && farmland(x, deep) < 0.1;

function carved(x, deep, spot) {
  const ragged = noise(spot.mapX * 60, spot.mapY * 60, 60, 433) * 16;
  const gap = riverGap(x, deep) + ragged;
  if (gap < 0) {
    return POOL;
  }

  const height = openLand(spot.mapX, spot.mapY, spot.height);
  const gorge = 2 + gap * 0.16 + Math.max(0, gap - 20) * 9;
  const banked = gap < 400 ? Math.min(height, gorge) : height;

  return banked < 40 && isPool(x, deep, spot.mapX, spot.mapY) ? POOL : banked;
}

export function detail(spot) {
  const x = spot.mapX * TILE;
  const deep = spot.mapY * TILE;
  const sites = sitesNear(x, deep);
  const isTaken = sites.some((site) => inside(site, site.outer, x, deep) >= 0);
  let height = isTaken ? 0 : carved(x, deep, spot);

  for (const site of sites) {
    height = shapeSite(site, x, deep, height);
  }

  const fall = fallNear(x, deep);

  return fall ? shapeFall(fall, height) : height;
}

// Stone banks, temples and the walls of the falls stand as they were shaped; only a natural shore slopes to the water.
export function coast({ distance, height, mapX, mapY }) {
  const x = mapX * TILE;
  const deep = mapY * TILE;
  if (sitesNear(x, deep).some((site) => inside(site, site.outer, x, deep) > -30)) {
    return Math.max(height, 2);
  }

  if (fallNear(x, deep)) {
    return Math.max(height, 1.5);
  }

  const beach = 0.5 + distance * 0.3 + Math.max(0, distance - 16) * 9;

  return Math.min(Math.max(height, 0.5), beach);
}

export const seabed = ({ distance }) => -Math.min(40, 0.6 - distance * 0.3);
