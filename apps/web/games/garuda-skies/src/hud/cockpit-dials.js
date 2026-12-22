import { DEGREE, TAU, clamp } from '../lib/scalar.js';
import { missilesAt } from '../sim/launching.js';
import { drawMeter } from '../ui/cards.js';
import { write } from '../ui/lettering.js';
import { PAINT } from '../ui/paint.js';
import { drawSilhouette } from '../ui/silhouette.js';
import { colorsOf } from './cockpit-panel.js';
import { drawGlassNumbers } from './cockpit-glass.js';
import { drawBlips } from './instruments.js';

const middleOf = ({ x, y, width, height }) => [x + width / 2, y + height / 2];

function drawScope(pixels, box, { flight, colors }) {
  const [x, y] = middleOf(box);
  const radius = box.width / 2 - 2;
  pixels.box([box.x, box.y, box.width, box.height], PAINT.ink);
  for (const share of [1, 0.66, 0.33]) {
    pixels.ring(x, y, radius * share, share === 1 ? colors.trim : PAINT.dusk);
  }

  const { you, match } = flight;
  const sweep = (match.time * 1.7) % TAU;
  for (let i = 0; i < 5; i++) {
    const angle = sweep - i * 0.05;
    const tip = [x + Math.sin(angle) * (radius - 1), y - Math.cos(angle) * (radius - 1)];
    pixels.line([x, y], tip, i ? PAINT.dusk : colors.glow);
  }

  const north = { x: x - Math.sin(you.jet.heading) * (radius - 4), align: 'center' };
  const y0 = y - Math.cos(you.jet.heading) * (radius - 4) - 3;
  write(pixels, 'N', { ...north, y: y0, color: colors.glow });
  drawBlips(pixels, { x, y, radius }, flight);
  pixels.box([x - 1, y - 2, 3, 5], PAINT.orange);
}

function horizonTone(above, across) {
  if (Math.abs(above) < 0.7) {
    return PAINT.bone;
  }

  const rung = Math.round(above / 9);
  const isRung = rung !== 0 && Math.abs(rung) < 6 && Math.abs(above - rung * 9) < 0.5;
  if (isRung && Math.abs(across) < (rung % 2 ? 5 : 10)) {
    return PAINT.bone;
  }

  return above > 0 ? PAINT.sky : PAINT.earth;
}

function drawHorizon(pixels, box, { you }) {
  const [middleX, middleY] = middleOf(box);
  const { bank, pitch } = you.jet;
  const [sine, cosine] = [Math.sin(bank), Math.cos(bank)];

  for (let y = box.y; y < box.y + box.height; y++) {
    for (let x = box.x; x < box.x + box.width; x++) {
      const [column, row] = [x - middleX, y - middleY];
      const above = -row * cosine - column * sine + (pitch / DEGREE) * 0.9;
      pixels.dot(x, y, horizonTone(above, column * cosine - row * sine));
    }
  }

  for (const side of [-1, 1]) {
    pixels.box([middleX + side * 14 - 6, middleY, 12, 2], PAINT.orange);
  }

  pixels.box([middleX - 1, middleY, 2, 2], PAINT.orange);
}

function drawStatus(pixels, box, { flight, colors }) {
  const { you } = flight;
  const { x, y, width, height } = box;
  const isSmall = width < 60;
  pixels.box([x, y, width, height], PAINT.ink);
  const size = isSmall ? 26 : 38;
  const share = you.hull / you.aircraft.fight.hull;
  const tone = share < 0.3 ? PAINT.red : colors.glow;
  drawSilhouette(pixels, you.aircraft.id, {
    x: x + (width - size) / 2,
    y: y + 3,
    size,
    color: tone,
  });

  const { reload } = you.aircraft.fight;
  you.rails.forEach((wait, i) => {
    const left = x + (isSmall ? 5 : 8) + (i > 1 ? width - (isSmall ? 34 : 48) : 0) + i * 8;
    const filled = Math.round((1 - clamp(wait / reload, 0, 1)) * 12);
    pixels.box([left, y + 12, 3, 12], PAINT.navy);
    pixels.box([left, y + 24 - filled, 3, filled], wait > 0 ? PAINT.brass : PAINT.bone);
  });

  const row = y + height - (isSmall ? 17 : 29);
  const meter = { x: x + 5, width: width - 10, height: isSmall ? 4 : 5 };
  drawMeter(pixels, { ...meter, y: row, share, color: tone });
  drawMeter(pixels, { ...meter, y: row + 9, share: you.boost, color: PAINT.orange });
  if (!isSmall) {
    write(pixels, 'Hull  Boost', {
      x: x + width / 2,
      y: row + 19,
      align: 'center',
      color: PAINT.mist,
    });
  }
}

const warningsFor = ({ match, you }) => [
  { label: 'Pull up', isOn: you.jet.pullingUp, urgent: true },
  { label: 'Missile', isOn: missilesAt(match, you).length > 0, urgent: true },
  { label: 'Boost', isOn: you.jet.burner > 0.3 },
  { label: 'Lock', isOn: you.lock.held >= 1 },
];

function drawLamps(pixels, { middle, top, isPhone }, flight) {
  const wide = isPhone ? 42 : 48;
  const blink = flight.match.time % 0.3 < 0.18;
  warningsFor(flight).forEach(({ label, isOn, urgent }, i) => {
    const x = middle + (i - 2) * wide + 1;
    const lit = urgent ? PAINT.red : PAINT.gold;
    const isLit = isOn && (blink || !urgent);
    pixels.box([x, top - 2, wide - 2, 11], PAINT.ink);
    pixels.box([x + 1, top - 1, wide - 4, 9], isLit ? lit : PAINT.metalDark);
    const place = { x: x + wide / 2 - 1, y: top, align: 'center' };
    write(pixels, label, { ...place, color: isLit ? PAINT.ink : PAINT.metal });
  });
}

export function drawDials(scene, layout, flight) {
  const { pixels } = scene;
  const parts = { flight, colors: colorsOf(flight.you.aircraft) };
  drawScope(pixels, layout.left, parts);
  drawHorizon(pixels, layout.center, flight);
  drawStatus(pixels, layout.right, parts);
  drawLamps(pixels, layout, flight);
  drawGlassNumbers(scene, layout, parts);
}
