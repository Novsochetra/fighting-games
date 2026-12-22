import { GUN } from '../data/rules.js';
import { clamp } from '../lib/scalar.js';
import { add, lengthOf, scale } from '../lib/vectors.js';
import { offsetBetween } from '../lib/wrapped.js';
import { leadOffset } from '../sim/aim.js';
import { drawnSpot, pathOf, spotOf } from '../sim/jet.js';
import { missilesAt } from '../sim/launching.js';
import { write } from '../ui/lettering.js';
import { PAINT } from '../ui/paint.js';

const EDGE = 22;
const NAMED_FROM = 2200;
const SCORE_ROWS = 46;

const isOn = ([x, y], { width, height }) => x > 6 && y > 6 && x < width - 6 && y < height - 6;

function drawBrackets(pixels, [x, y], half, color) {
  const arm = Math.max(3, Math.round(half * 0.45));
  for (const side of [-1, 1]) {
    for (const end of [-1, 1]) {
      const [cornerX, cornerY] = [Math.round(x + side * half), Math.round(y + end * half)];
      pixels.run(side < 0 ? cornerX : cornerX - arm + 1, cornerY, arm, color);
      pixels.box([cornerX, end < 0 ? cornerY : cornerY - arm + 1, 1, arm], color);
    }
  }
}

function drawTag({ pixels }, seat, { spot, half, distance, color }) {
  const y = spot[1] - half - 13;
  write(pixels, seat.name, { x: spot[0], y, align: 'center', color, edge: PAINT.ink });
  const range = `${(distance / 1000).toFixed(1)}`;
  const below = { x: spot[0], y: spot[1] + half + 5, align: 'center' };
  write(pixels, range, { ...below, color: PAINT.bone, edge: PAINT.ink });
}

function drawEdgeArrow({ pixels, pose, floor }, offset, color) {
  const [right, up] = pose.axes;
  const across = offset[0] * right[0] + offset[1] * right[1] + offset[2] * right[2];
  const above = offset[0] * up[0] + offset[1] * up[1] + offset[2] * up[2];
  const size = Math.hypot(across, above) || 1;
  const [wayX, wayY] = [across / size, -above / size];
  const reachX = pixels.width / 2 - EDGE;
  const middle = pixels.height / 2;
  const reachY = wayY > 0 ? floor - middle - EDGE - 14 : middle - SCORE_ROWS - 10;
  const reach = Math.min(
    reachX / Math.max(Math.abs(wayX), 0.01),
    reachY / Math.max(Math.abs(wayY), 0.01),
  );
  const x = pixels.width / 2 + wayX * reach;
  const y = middle + wayY * reach;

  for (let row = 0; row < 7; row++) {
    const half = row * 0.62;
    const [backX, backY] = [x - wayX * row, y - wayY * row];
    const from = [Math.round(backX - wayY * half), Math.round(backY + wayX * half)];
    pixels.line(from, [Math.round(backX + wayY * half), Math.round(backY - wayX * half)], color);
  }
}

function drawLock({ pixels, hud }, seat, { spot, half }, { held }) {
  const isLocked = held >= 1;
  const reach = half + 3 + Math.round((1 - held) * 16);
  const isShown = isLocked || hud.time % 0.16 < 0.1;
  if (isShown) {
    drawBrackets(pixels, spot, reach, isLocked ? PAINT.red : PAINT.gold);
  }

  if (isLocked) {
    const place = { x: spot[0], y: spot[1] - half - 24, align: 'center' };
    write(pixels, 'Lock', { ...place, color: PAINT.red, edge: PAINT.ink });
  }

  const share = clamp(seat.hull / seat.aircraft.fight.hull, 0, 1);
  const width = half * 2;
  pixels.run(spot[0] - half, spot[1] + half + 2, width, PAINT.ink);
  pixels.run(spot[0] - half, spot[1] + half + 2, Math.round(width * share), PAINT.red);
}

function drawRival(scene, flight, seat) {
  const { you } = flight;
  const { pixels, pose, project } = scene;
  const offset = offsetBetween(pose.eye, drawnSpot(seat.jet));
  const isPrey = you.lock.target === seat.id;
  const color = isPrey ? PAINT.gold : PAINT.red;
  const place = project(drawnSpot(seat.jet));

  if (!place || !isOn(place, pixels)) {
    drawEdgeArrow(scene, offset, color);
    return;
  }

  const spot = place.map(Math.round);
  const distance = lengthOf(offset);
  const half = Math.round(clamp(6200 / distance, 7, 26));
  if (isPrey) {
    drawLock(scene, seat, { spot, half }, you.lock);
  }

  // A name as high as the score and the clock would be written over them.
  const hasRoom = spot[1] - half > scene.area.top + SCORE_ROWS;
  if (hasRoom && (distance < NAMED_FROM || isPrey)) {
    drawTag(scene, seat, { spot, half, distance, color });
  } else {
    drawBrackets(pixels, spot, 4, color);
  }
}

export function drawRivals(scene, flight) {
  const { seats } = flight.match;
  seats
    .filter((seat) => seat !== flight.you && seat.alive)
    .forEach((seat) => drawRival(scene, flight, seat));

  for (const missile of missilesAt(flight.match, flight.you)) {
    const place = scene.project(missile.spot);
    if (scene.hud.time % 0.2 < 0.12 && place && isOn(place, scene.pixels)) {
      const [x, y] = place.map(Math.round);
      drawBrackets(scene.pixels, [x, y], 6, PAINT.red);
    } else if (!place || !isOn(place, scene.pixels)) {
      drawEdgeArrow(scene, offsetBetween(scene.pose.eye, missile.spot), PAINT.bone);
    }
  }
}

const glowOf = (hud) => (hud.time - hud.hitAt < 0.12 ? PAINT.gold : PAINT.bone);

export function drawAims(scene, { you, match }) {
  const { pixels, project, hud, inside } = scene;
  const nose = add(spotOf(you.jet), scale(pathOf(you.jet), 900));
  const place = project(nose);
  if (place && inside < 0.99) {
    const [x, y] = place.map(Math.round);
    const color = glowOf(hud);
    pixels.ring(x, y, 5, PAINT.ink);
    pixels.ring(x, y, 4, color);
    for (const [wayX, wayY] of [
      [1, 0],
      [-1, 0],
      [0, 1],
      [0, -1],
    ]) {
      pixels.line([x + wayX * 6, y + wayY * 6], [x + wayX * 9, y + wayY * 9], color);
    }

    pixels.dot(x, y, color);
  }

  const target = match.seats.find(({ id }) => id === (you.gun.target ?? you.lock.target));
  if (
    target?.alive &&
    lengthOf(offsetBetween(spotOf(you.jet), spotOf(target.jet))) < GUN.reach * 1.5
  ) {
    const lead = project(add(spotOf(you.jet), leadOffset(you.jet, target.jet, GUN.speed)));
    if (lead) {
      const [x, y] = lead.map(Math.round);
      pixels.ring(x, y, 3, you.gun.firing ? PAINT.orange : PAINT.teal);
      pixels.dot(x, y, PAINT.bone);
    }
  }
}
