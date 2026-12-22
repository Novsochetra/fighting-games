import { RAIL_COUNT } from '../data/rules.js';
import { TAU, clamp } from '../lib/scalar.js';
import { offsetBetween } from '../lib/wrapped.js';
import { spotOf } from '../sim/jet.js';
import { missilesAt } from '../sim/launching.js';
import { drawMeter } from '../ui/cards.js';
import { write } from '../ui/lettering.js';
import { PAINT, withOpacity } from '../ui/paint.js';

const FEET = 3.28084;
const KNOTS = 1.94384;
export const RADAR_REACH = 3200;

export const speedWords = ({ speed }) => String(Math.round((speed * KNOTS * 1.55) / 5) * 5);
export const heightWords = ({ y }) => String(Math.round((y * FEET) / 10) * 10);

const hullColor = (share) => {
  if (share < 0.3) {
    return PAINT.red;
  }

  return share < 0.6 ? PAINT.gold : PAINT.teal;
};

export function drawBlips(pixels, { x, y, radius }, { match, you }) {
  const { heading } = you.jet;
  const [sine, cosine] = [Math.sin(heading), Math.cos(heading)];

  const plot = (spot, draw) => {
    const [east, , north] = offsetBetween(spotOf(you.jet), spot);
    const reach = Math.hypot(east, north);
    const share = Math.min(1, reach / RADAR_REACH) * (radius - 2);
    const across = (east * cosine - north * sine) / Math.max(reach, 1);
    const ahead = (east * sine + north * cosine) / Math.max(reach, 1);
    draw(Math.round(x + across * share), Math.round(y - ahead * share));
  };

  for (const seat of match.seats.filter((other) => other !== you && other.alive)) {
    const color = you.lock.target === seat.id ? PAINT.gold : PAINT.red;
    plot(spotOf(seat.jet), (blipX, blipY) => pixels.box([blipX - 1, blipY - 1, 3, 3], color));
  }

  for (const missile of missilesAt(match, you)) {
    plot(missile.spot, (blipX, blipY) => pixels.dot(blipX, blipY, PAINT.bone));
  }
}

export function drawRadar(pixels, dial, flight) {
  const { x, y, radius } = dial;
  const { you, match } = flight;
  pixels.disc(x, y, radius + 1, withOpacity(PAINT.ink, 0.72));
  pixels.ring(x, y, radius, PAINT.slate);
  pixels.ring(x, y, radius / 2, PAINT.dusk);

  const sweep = (match.time * 1.7) % TAU;
  const tip = [x + Math.sin(sweep) * (radius - 1), y - Math.cos(sweep) * (radius - 1)];
  pixels.line([x, y], tip, PAINT.pine);

  const north = -you.jet.heading;
  const spot = { x: x + Math.sin(north) * radius, y: y - Math.cos(north) * radius - 3 };
  write(pixels, 'N', { ...spot, align: 'center', color: PAINT.bone, edge: PAINT.ink });

  drawBlips(pixels, dial, flight);
  pixels.run(x - 1, y, 3, PAINT.orange);
  pixels.box([x, y - 2, 1, 5], PAINT.orange);
}

export function drawRails(pixels, { x, y, wide = 9 }, { you, hud }) {
  const jolt = hud.time - hud.storesAt < 0.2 ? Math.round(Math.sin(hud.time * 90) * 2) : 0;
  const { reload } = you.aircraft.fight;

  you.rails.forEach((wait, i) => {
    const left = x + jolt + i * wide;
    const filled = Math.round((1 - clamp(wait / reload, 0, 1)) * 13);
    pixels.box([left - 1, y - 1, 5, 16], PAINT.ink);
    pixels.box([left + 1, y, 1, 14], PAINT.dusk);
    pixels.box([left, y + 14 - filled, 3, filled], wait > 0 ? PAINT.brass : PAINT.bone);
    if (wait <= 0) {
      pixels.dot(left + 1, y - 1, PAINT.red);
      pixels.run(left, y + 12, 3, PAINT.orange);
    }
  });
}

function drawMeters({ pixels }, { x, y, width }, { you }) {
  const share = you.hull / you.aircraft.fight.hull;
  write(pixels, 'Hull', { x, y, color: PAINT.bone, edge: PAINT.ink });
  drawMeter(pixels, { x: x + 36, y: y + 1, width, height: 5, share, color: hullColor(share) });
  write(pixels, 'Boost', { x, y: y + 11, color: PAINT.bone, edge: PAINT.ink });
  const color = you.boostSpent ? PAINT.rust : PAINT.orange;
  drawMeter(pixels, { x: x + 36, y: y + 12, width, height: 5, share: you.boost, color });
}

function drawNumbers({ pixels }, { x, y, align = 'left' }, { you }) {
  const style = { x, align, edge: PAINT.ink };
  write(pixels, `${speedWords(you.jet)} kt`, { ...style, y, color: PAINT.bone });
  write(pixels, `${heightWords(you.jet)} ft`, { ...style, y: y + 11, color: PAINT.mist });
}

// On a phone the thumbs are at the bottom, so the meters go to the top.
export function drawInstruments(scene, flight) {
  const { pixels, area, inside, hud } = scene;
  if (inside > 0.5) {
    return;
  }

  const stores = { ...flight, you: flight.you, hud };
  if (area.isPhone) {
    drawMeters(scene, { x: area.left, y: area.top + 28, width: 58 }, flight);
    drawRails(pixels, { x: area.left + 1, y: area.top + 52 }, stores);
    drawRadar(pixels, { x: area.right - 74, y: area.top + 24, radius: 22 }, flight);
    return;
  }

  drawRadar(pixels, { x: area.left + 32, y: area.bottom - 34, radius: 31 }, flight);
  drawMeters(scene, { x: area.left + 76, y: area.bottom - 20, width: 84 }, flight);
  drawNumbers(
    scene,
    { x: area.right - RAIL_COUNT * 9 - 12, y: area.bottom - 18, align: 'right' },
    flight,
  );
  drawRails(pixels, { x: area.right - RAIL_COUNT * 9 + 2, y: area.bottom - 16 }, stores);
}
