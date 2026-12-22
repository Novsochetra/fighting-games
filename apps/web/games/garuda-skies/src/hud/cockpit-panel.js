import { COCKPIT_COLORS } from '../art/cockpits.js';
import { clamp } from '../lib/scalar.js';
import { PAINT, packCode, withOpacity } from '../ui/paint.js';

export function colorsOf({ id }) {
  const { frame, trim, glow } = COCKPIT_COLORS[id] ?? COCKPIT_COLORS.hanuman;
  const [dark, plain, lit] = frame.map(packCode);

  return { dark, plain, lit, trim: packCode(trim), glow: packCode(glow) };
}

const FARTHEST_SILL = 1.1;

function hoodAt({ middle, top, isPhone }, { x, wide }) {
  const away = clamp((x - middle) / wide, -FARTHEST_SILL, FARTHEST_SILL);

  return Math.round(top - 8 + away * away * (isPhone ? 22 : 34));
}

// `wide` is how far the hood runs from its middle to the edge of an unturned view; past it goes the
// sill the canopy closes on, on round the pilot.
export function drawSill(sheet, layout, { colors, wide }) {
  for (let x = 0; x < sheet.width; x++) {
    const hood = hoodAt(layout, { x, wide });
    sheet.box([x, hood, 1, sheet.height - hood], colors.plain);
    sheet.box([x, hood, 1, 9], colors.dark);
    sheet.dot(x, hood, colors.lit);
    sheet.box([x, hood + 9, 1, 3], PAINT.ink);
    sheet.dot(x, hood + 10, colors.trim);
    sheet.shade([x, hood + 11, 1, 26], { color: colors.lit, density: 0.24 });
    sheet.shade([x, hood + 50, 1, 80], { color: colors.dark, density: 0.45 });
  }
}

function drawBow(sheet, { top }, colors) {
  const wide = Math.round(sheet.width * 0.16);
  for (let y = 0; y < top + 40; y++) {
    const rise = clamp((top + 20 - y) / (top + 20), 0, 1);
    const lean = Math.round(wide * rise ** 2.2) - 8;
    for (const side of [-1, 1]) {
      const x = side < 0 ? lean : sheet.width - lean - 13;
      sheet.run(x, y, 13, colors.dark);
      sheet.run(side < 0 ? x + 8 : x + 2, y, 3, colors.plain);
      sheet.dot(side < 0 ? x + 12 : x, y, colors.lit);
      sheet.dot(side < 0 ? x - 1 : x + 13, y, PAINT.ink);
    }
  }
}

function drawGlass(sheet, { middle, glass }, colors) {
  const { half, top, bottom } = glass;
  const tint = withOpacity(PAINT.ink, 0.15);
  for (let y = top; y < bottom; y++) {
    const cut = Math.max(0, 9 - (y - top));
    sheet.run(middle - half + cut, y, half * 2 - cut * 2, tint);
    for (const side of [-1, 1]) {
      const x = middle + side * (half - cut);
      sheet.dot(x, y, colors.lit);
      if (y > bottom - 40) {
        sheet.run(x - 1, y, 3, colors.dark);
      }
    }
  }

  sheet.box([middle - 46, bottom - 5, 92, 7], colors.dark);
  sheet.run(middle - 46, bottom - 5, 92, colors.lit);
}

function drawBezel(sheet, { x, y, width, height }, colors) {
  sheet.box([x - 6, y - 6, width + 12, height + 12], PAINT.ink);
  sheet.box([x - 5, y - 5, width + 10, height + 10], colors.plain);
  sheet.run(x - 5, y - 5, width + 10, colors.lit);
  sheet.box([x - 5, y - 5, 1, height + 10], colors.lit);
  sheet.box([x - 1, y - 1, width + 2, height + 2], PAINT.ink);

  const keys = Math.floor(width / 13);
  for (let i = 0; i < keys; i++) {
    const left = x + 3 + i * Math.floor(width / keys);
    sheet.box([left, y - 4, 7, 2], colors.lit);
    sheet.box([left, y + height + 2, 7, 2], colors.dark);
  }
}

const SWITCHES = [1, 0, 1, 1, 0, 1, 1];

function drawSwitches(sheet, layout, colors) {
  const { left, right, half } = layout;
  if (layout.isPhone || half < 260) {
    return;
  }

  for (const side of [-1, 1]) {
    const start = side < 0 ? left.x - 82 : right.x + right.width + 16;
    sheet.box([start, left.y - 2, 66, 82], PAINT.ink);
    sheet.box([start + 1, left.y - 1, 64, 80], colors.dark);
    SWITCHES.forEach((isUp, i) => {
      const x = start + 6 + i * 8;
      sheet.box([x, left.y + 8, 5, 12], PAINT.ink);
      sheet.box([x + 1, left.y + (isUp ? 9 : 14), 3, 5], i === 3 ? colors.trim : PAINT.mist);
    });
    for (let i = 0; i < 3; i++) {
      sheet.disc(start + 14 + i * 19, left.y + 40, 6, PAINT.ink);
      sheet.disc(start + 14 + i * 19, left.y + 39, 5, colors.lit);
      sheet.box([start + 14 + i * 19, left.y + 35, 1, 4], PAINT.bone);
    }

    for (let row = 0; row < 4; row++) {
      sheet.box([start + 8, left.y + 56 + row * 5, 50, 2], colors.plain);
    }
  }
}

export function drawPanel(sheet, layout, aircraft) {
  const colors = colorsOf(aircraft);
  drawBow(sheet, layout, colors);
  drawGlass(sheet, layout, colors);
  drawSill(sheet, layout, { colors, wide: layout.middle });
  [layout.left, layout.center, layout.right].forEach((box) => drawBezel(sheet, box, colors));
  drawSwitches(sheet, layout, colors);
}
