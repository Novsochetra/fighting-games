import { WALL_SOLDIER_COLORS as COLORS } from '../../art/wall-soldier-colors.js';
import { WALL_EYES } from '../../data/wall-soldiers.js';
import { drawEnemyFrame } from '../fighters/enemy-sprites.js';
import { ellipseRows, fillRows } from '../fx/fine-pixels.js';

const SEAM_FRAMES = 8;
export const WHOLE_SEAM = SEAM_FRAMES - 1;
export const seamFrame = (share) => Math.min(WHOLE_SEAM, Math.floor(share * SEAM_FRAMES));

// the glow by the seam, as copies of it one, two and three pixels out
const GLOW = [
  [1, 0.4],
  [2, 0.2],
  [3, 0.1],
];
const AROUND = [
  [-1, 0],
  [1, 0],
  [0, -1],
  [0, 1],
];

// the light falls on the wall about him and on the road at his feet in many faint steps, each with a
// broken edge, as a smooth disc of light would not look drawn
const MIDDLE = 18;
const TOOTH = [0, 2.5, 1, 3.5];
const broken = (rows) =>
  rows.map((row, i) => ({ ...row, half: row.half + TOOTH[i % TOOTH.length] }));
const HALOS = [
  [38, 41],
  [32, 36],
  [26, 31],
  [21, 26],
  [16, 22],
  [12, 18],
].map(([wide, tall]) => broken(ellipseRows(wide, tall)).filter(({ dy }) => dy < MIDDLE));
const POOLS = [
  [32, 4],
  [23, 2.5],
  [14, 1.5],
].map(([wide, tall]) => broken(ellipseRows(wide, tall)));

export function drawSeam(painter, sheets, { at, frame, strength }) {
  for (const [out, alpha] of GLOW) {
    painter.alpha(alpha * strength);
    for (const [right, down] of AROUND) {
      const spot = { x: at.x + right * out, y: at.y + down * out };
      const seam = { ...at, ...spot, frame: ['seam', frame], tint: COLORS.seam };
      drawEnemyFrame(painter, sheets, seam);
    }
  }

  painter.alpha(strength);
  drawEnemyFrame(painter, sheets, { ...at, frame: ['seam', frame] });
  painter.alpha(1);
}

export function drawHalo({ context }, { x, y }, strength) {
  context.save();
  context.globalCompositeOperation = 'lighter';
  context.fillStyle = COLORS.seamDeep;
  context.globalAlpha = 0.085 * strength;
  for (const rows of HALOS) {
    fillRows(context, { x, y: y - MIDDLE, rows });
  }

  context.globalAlpha = 0.16 * strength;
  for (const rows of POOLS) {
    fillRows(context, { x, y: y + 6, rows });
  }

  context.restore();
}

export function drawEyes(painter, { place, share }) {
  const { ahead, up } = WALL_EYES[place.kind];
  const x = place.x + ahead * place.facing;
  const y = place.y - up;
  const gleam = Math.round(6 * Math.sin(share * Math.PI));
  const high = Math.round(gleam / 3);

  painter.use(COLORS.seam).alpha(0.5);
  painter.rect(x - 2, y - 1, 6, 3);
  painter.use(COLORS.hot).alpha(1);
  painter.rect(x - gleam, y, gleam * 2 + 1, 1).rect(x, y - high, 1, high * 2 + 1);
  painter.rect(x - 1, y, 1, 1).rect(x + 2, y, 1, 1);
}
