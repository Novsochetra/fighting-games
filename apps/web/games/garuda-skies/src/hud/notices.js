import { ordinal, placeOf } from '../sim/standings.js';
import { heightOf, widthOf, write, writeRamp } from '../ui/lettering.js';
import { PAINT } from '../ui/paint.js';
import { drawSilhouette } from '../ui/silhouette.js';

export const clockWords = (seconds) => {
  const left = Math.ceil(seconds);

  return `${Math.floor(left / 60)}:${String(left % 60).padStart(2, '0')}`;
};

function drawClock({ pixels, area }, { match }) {
  const isShort = match.left < 30.5;
  const isBig = isShort && match.left % 1 > 0.7;
  const place = { x: area.middle, y: area.top - (isBig ? 1 : 0), align: 'center', size: 2 };
  const color = isShort ? PAINT.red : PAINT.bone;
  write(pixels, clockWords(match.left), { ...place, color, edge: PAINT.ink });
  const goal = `First to ${match.rules.goal}`;
  const under = { x: area.middle, y: area.top + 19, align: 'center' };
  write(pixels, goal, { ...under, color: PAINT.mist, edge: PAINT.ink });
}

export function drawScore(scene, flight) {
  const { match, you } = flight;
  if (match.rules.endless) {
    return;
  }

  const { pixels, area } = scene;
  const place = placeOf(match.seats, you);
  const color = place === 1 ? PAINT.gold : PAINT.bone;
  const points = { x: area.left, y: area.top, size: 3 };
  write(pixels, String(you.points), { ...points, color, edge: PAINT.ink });
  const left = area.left + widthOf(String(you.points), { size: 3 }) + 7;
  write(pixels, ordinal(place), { x: left, y: area.top + 1, color, edge: PAINT.ink });
  const crowd = `of ${match.seats.length}`;
  write(pixels, crowd, { x: left, y: area.top + 13, color: PAINT.mist, edge: PAINT.ink });
  drawClock(scene, flight);

  if (match.phase === 'ready') {
    drawCountdown(scene, match.countdown);
  }
}

function drawCountdown({ pixels, area }, countdown) {
  const count = Math.ceil(countdown);
  if (count > 3) {
    const words = { x: area.middle, y: pixels.height * 0.3, size: 2, align: 'center' };
    write(pixels, 'Get ready', { ...words, color: PAINT.bone, edge: PAINT.ink });
    return;
  }

  const size = countdown % 1 > 0.8 ? 8 : 6;
  const y = Math.round(pixels.height * 0.32 - heightOf(size) / 2);
  const style = { x: area.middle, y, size, align: 'center' };
  write(pixels, count, { ...style, color: PAINT.ink, edge: PAINT.ink, edgeSize: 2 });
  writeRamp(pixels, count, { ...style, colors: [PAINT.bone, PAINT.gold, PAINT.orange] });
}

// Edged words stand a dot wider than plain ones.
const EDGED = { gap: 2 };

const nameColor = (seat, you) => (seat === you ? PAINT.orange : PAINT.bone);

// On a phone the radar has the corner: the news goes beside it, or under it where there is no room.
function feedPlace({ right, top, isPhone, isUpright }) {
  if (isUpright) {
    return { right, top: top + 50 };
  }

  return { right: isPhone ? right - 102 : right, top: top + 2 };
}

export function drawFeed({ pixels, area, hud }, { you }) {
  const corner = feedPlace(area);
  hud.feed.forEach(({ killer, seat, at }, i) => {
    const age = hud.time - at;
    const slide = Math.max(0, 1 - age * 6) * 40;
    const y = corner.top + i * 13;
    const right = corner.right + slide;
    const style = { y, align: 'right', edge: PAINT.ink };
    write(pixels, seat.name, { ...style, x: right, color: nameColor(seat, you) });
    const left = right - widthOf(seat.name, EDGED) - 7;
    drawSilhouette(pixels, (killer ?? seat).aircraft.id, {
      x: Math.round(left) - 11,
      y: y - 2,
      size: 11,
      color: PAINT.red,
    });

    if (killer) {
      write(pixels, killer.name, { ...style, x: left - 16, color: nameColor(killer, you) });
    }
  });
}

const RAMPS = {
  gold: [PAINT.bone, PAINT.gold, PAINT.orange],
  red: [PAINT.bone, PAINT.red, PAINT.wine],
  teal: [PAINT.bone, PAINT.teal, PAINT.pine],
};

export function drawBanner({ pixels, area }, { words, tone, note }, age) {
  const size = area.width < 560 ? 2 : 3;
  const drop = Math.max(0, 1 - age * 9) * 14;
  const y = Math.round(pixels.height * 0.25 - drop);
  const style = { x: area.middle, y, size, align: 'center' };
  write(pixels, words, { ...style, color: PAINT.ink, edge: PAINT.ink, edgeSize: 2 });
  writeRamp(pixels, words, { ...style, colors: RAMPS[tone] });

  if (note) {
    const under = { x: area.middle, y: y + heightOf(size) + 6, align: 'center' };
    write(pixels, note, { ...under, color: PAINT.bone, edge: PAINT.ink });
  }

  const half = widthOf(words, { size }) / 2 + 12;
  const line = Math.min(1, age * 5) * 34;
  for (const side of [-1, 1]) {
    const x = side < 0 ? area.middle - half - line : area.middle + half;
    pixels.run(x, y + heightOf(size) / 2, line, RAMPS[tone][1]);
  }
}
