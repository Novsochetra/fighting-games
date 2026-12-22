import { COARSE_GRID } from '../config.js';
import { seededRandom } from '../lib/random.js';
import { coarseIndex } from './rows.js';

const STEPS = 40;
const DEEPEST = -12;

function erosionBrush(radius) {
  const brush = [];
  let total = 0;

  for (let y = -radius; y <= radius; y++) {
    for (let x = -radius; x <= radius; x++) {
      const share = radius + 0.5 - Math.sqrt(x * x + y * y);
      if (share > 0) {
        brush.push([x, y, share]);
        total += share;
      }
    }
  }

  return brush.map(([x, y, share]) => [x, y, share / total]);
}

function dropSoil(land, x, y, amount) {
  const cellX = Math.floor(x);
  const cellY = Math.floor(y);
  const alongX = x - cellX;
  const alongY = y - cellY;

  land[coarseIndex(cellX, cellY)] += amount * (1 - alongX) * (1 - alongY);
  land[coarseIndex(cellX + 1, cellY)] += amount * alongX * (1 - alongY);
  land[coarseIndex(cellX, cellY + 1)] += amount * (1 - alongX) * alongY;
  land[coarseIndex(cellX + 1, cellY + 1)] += amount * alongX * alongY;
}

function digSoil(land, brush, spot, amount) {
  for (let i = 0; i < brush.length; i++) {
    const [brushX, brushY, share] = brush[i];
    land[coarseIndex(spot.x + brushX, spot.y + brushY)] -= amount * share;
  }
}

// Filled in place: a droplet asks for this dozens of times, and a new object each time is slow.
function feelGround(land, footing, x, y) {
  const cellX = Math.floor(x);
  const cellY = Math.floor(y);
  const alongX = x - cellX;
  const alongY = y - cellY;
  const h00 = land[coarseIndex(cellX, cellY)];
  const h10 = land[coarseIndex(cellX + 1, cellY)];
  const h01 = land[coarseIndex(cellX, cellY + 1)];
  const h11 = land[coarseIndex(cellX + 1, cellY + 1)];

  footing.slopeX = (h10 - h00) * (1 - alongY) + (h11 - h01) * alongY;
  footing.slopeY = (h01 - h00) * (1 - alongX) + (h11 - h10) * alongX;
  footing.height =
    (h00 * (1 - alongX) + h10 * alongX) * (1 - alongY) +
    (h01 * (1 - alongX) + h11 * alongX) * alongY;
}

function turnDownhill(droplet, footing) {
  droplet.headingX = droplet.headingX * 0.12 - footing.slopeX * 0.88;
  droplet.headingY = droplet.headingY * 0.12 - footing.slopeY * 0.88;
  const { headingX, headingY } = droplet;
  const length = Math.sqrt(headingX * headingX + headingY * headingY) || 1;

  droplet.headingX /= length;
  droplet.headingY /= length;
}

function carrySoil({ land, brush }, droplet, fall, last) {
  const capacity = Math.max(-fall, 0.4) * Math.min(droplet.speed, 3) * droplet.water * 0.7;

  if (droplet.soil > capacity || fall > 0) {
    const drop = fall > 0 ? Math.min(fall, droplet.soil) : (droplet.soil - capacity) * 0.25;
    droplet.soil -= drop;
    dropSoil(land, last.x, last.y, drop);
    return;
  }

  const dig = Math.min((capacity - droplet.soil) * 0.16, -fall * 0.35);
  digSoil(land, brush, { x: Math.floor(last.x), y: Math.floor(last.y) }, dig);
  droplet.soil += dig;
}

function runDroplet(ground, random, footing) {
  const { land } = ground;
  const droplet = { headingX: 0, headingY: 0, speed: 1, water: 1, soil: 0 };
  let x = random() * COARSE_GRID;
  let y = random() * COARSE_GRID;
  feelGround(land, footing, x, y);

  for (let i = 0; i < STEPS && footing.height > DEEPEST; i++) {
    turnDownhill(droplet, footing);
    const { height } = footing;
    const last = { x, y };
    x += droplet.headingX;
    y += droplet.headingY;
    feelGround(land, footing, x, y);

    const fall = footing.height - height;
    carrySoil(ground, droplet, fall, last);
    droplet.speed = Math.sqrt(Math.max(0.05, droplet.speed * droplet.speed - fall * 0.05));
    droplet.water *= 0.97;
  }
}

export function erode({ recipe, land }) {
  const random = seededRandom(90210);
  const ground = { land, brush: erosionBrush(2) };
  const footing = { slopeX: 0, slopeY: 0, height: 0 };

  for (let i = 0; i < recipe.droplets; i++) {
    runDroplet(ground, random, footing);
  }

  return { land };
}
