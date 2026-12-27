import { shadeColor } from '../../lib/color.js';

// a small puff of dust as it lives out its time, whole pixels to the end: `o` its own tone, `+` a step lighter, never
// on its edge. It swells, opens and ends in single grains.
const PUFFS = [
  ['.oo.', 'oooo'],
  ['..oo..', '.o++o.', 'oooooo'],
  ['.oo.o.', 'o++ooo', '.oooo.'],
  ['.o...o', 'o.oo..', '..o.oo'],
  ['.....o', '.o....', '...o..'],
  ['...o', 'o...'],
];
const LIT = 0.16;
const SHADE = -0.3;
// a chip of stone, clay or wood as it turns: `-` a step darker
const CHIPS = [
  ['.++', 'oo-'],
  ['.+', 'o+', '-o'],
  ['++.', '-oo'],
  ['o+', 'oo', '-.'],
];
const TURN_TICKS = 4;
// slower than this it lies on the floor
const AT_REST = 0.4;

function puffAt({ life, maxLife, size }) {
  const share = 1 - Math.max(0, life) / maxLife;
  const least = size > 1 ? 0 : 3;

  return PUFFS[Math.min(PUFFS.length - 1, least + Math.floor(share * (PUFFS.length - least)))];
}

function drawRows(painter, rows, { left, top, tones, isMirrored = false }) {
  const width = rows[0].length;
  rows.forEach((row, down) => {
    [...row].forEach((mark, across) => {
      if (tones[mark]) {
        const x = isMirrored ? width - 1 - across : across;
        painter.use(tones[mark]).rect(left + x, top + down, 1, 1);
      }
    });
  });
}

// dust that never goes see-through (a mission's `solidDust`); one that flies to the left is the mirror of its twin
export function drawSolidDust(painter, particle) {
  const rows = puffAt(particle);
  const tones = { o: particle.color, '+': shadeColor(particle.color, LIT) };
  const left = Math.round(particle.x - rows[0].length / 2);
  const top = Math.round(particle.y) - rows.length + 1;

  drawRows(painter, rows, { left, top, tones, isMirrored: particle.vx < 0 });
}

export function drawSolidChip(painter, { x, y, life, maxLife, color, vx, vy }) {
  const turned = Math.abs(vy) < AT_REST ? 0 : Math.floor((maxLife - life) / TURN_TICKS);
  const rows = CHIPS[turned % CHIPS.length];
  const tones = { o: color, '+': shadeColor(color, LIT), '-': shadeColor(color, SHADE) };

  drawRows(painter, rows, {
    ...{ left: Math.round(x), top: Math.round(y) - rows.length + 1 },
    ...{ tones, isMirrored: vx < 0 },
  });
}

export function drawSolidGrain(painter, { x, y, color }) {
  painter.use(color).rect(x, y, 1, 1);
}
