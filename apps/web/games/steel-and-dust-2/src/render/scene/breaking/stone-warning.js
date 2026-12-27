import { STONE_BREAK_COLORS, WOOD_BREAK_COLORS } from '../../../art/lake-colors.js';
import { FALLING_PLANKS } from '../../../data/lake-hazards.js';
import { groundAt } from '../../../sim/stage/terrain.js';
import { trait } from '../ambient/motion.js';

const { crack, lip } = STONE_BREAK_COLORS;
// how deep a stretch of roof is, its walked line on the first row, and how deep a deck of boards
const [DEPTH, BOARDS_DEPTH] = [33, 9];
// cracks end over its moulding
const CRACK_ROWS = 27;
// and gape in their first rows
const OPEN_ROWS = 4;
const CRACK_EVERY = 16;
const STREAMS = 5;
const GRAINS = 5;
const CHIPS = 7;

// how a crack goes down through the three courses of a roof: it takes another way in every joint, and once inside each stone
const BENDS = [
  { to: 5, slant: 0.6 },
  { to: 14, slant: -0.35 },
  { to: 18, slant: 1 },
  { to: 24, slant: -0.75 },
  { to: CRACK_ROWS, slant: 0.5 },
];

const slantAt = (row) => BENDS.find(({ to }) => row < to).slant;

function drawCrack(context, { x, y, rows, seed }) {
  const way = (trait(seed, 5) < 0.5 ? 1 : -1) * (0.7 + 0.6 * trait(seed, 3));
  let aside = 0;
  for (let row = 0; row < rows; row++) {
    const wide = row < OPEN_ROWS ? 2 : 1;
    const left = x + Math.round(aside);
    aside += slantAt(row) * way;
    context.fillStyle = crack;
    context.fillRect(left, y + row, wide, 1);
    if (wide === 2) {
      context.fillStyle = lip;
      context.fillRect(left + wide, y + row, 1, 1);
    }
  }
}

function drawCracks(context, { plank, width, progress }) {
  const count = Math.floor(width / CRACK_EVERY);
  for (let i = 0; i < count; i++) {
    const seed = plank.x + i;
    const x = Math.round(plank.x - width / 2 + (i + 0.25 + trait(seed, 6) * 0.5) * CRACK_EVERY);
    const late = trait(seed, 7) * 0.35;
    const deep = CRACK_ROWS * (0.45 + 0.55 * trait(seed, 8));
    const rows = Math.round(deep * Math.min(1, Math.max(0, (progress - late) / 0.55)));
    drawCrack(context, { x, y: plank.y, rows, seed });
  }
}

export function drawGrit(context, { plank, width, progress, terrain, depth, grit }) {
  for (let stream = 0; stream < STREAMS; stream++) {
    const x = Math.round(plank.x - width / 2 + ((stream + 0.5) * width) / STREAMS);
    const from = plank.y + depth;
    const drop = groundAt(terrain, x) - from;
    for (let grain = 0; grain < GRAINS * progress; grain++) {
      const age = (plank.time + grain * 7 + stream * 11) % 28;
      const fallen = 0.5 + 0.12 * age * age;
      if (fallen < drop && age <= plank.time) {
        const aside = Math.round((trait(grain + stream * 9, 1) - 0.5) * 5);
        context.fillStyle = grit[(grain + stream) % grit.length];
        context.fillRect(x + aside, Math.round(from + fallen), 1, 1 + (age >> 3));
      }
    }
  }
}

function drawChips(context, { plank, width, progress, chip }) {
  for (let i = 0; i < CHIPS; i++) {
    const age = (plank.time + i * 5) % 17;
    const up = (1 + trait(i, 4)) * (0.6 + progress) * age - 0.17 * age * age;
    if (up > 0 && age <= plank.time) {
      const x =
        plank.x +
        (trait(i + (plank.time - age), 2) - 0.5) * width * 0.9 +
        (i % 2 ? 1 : -1) * age * 0.3;
      const size = i % 3 ? 1 : 2;
      context.fillStyle = chip[i % chip.length];
      context.fillRect(Math.round(x), Math.round(plank.y - up - size), size, size);
    }
  }
}

const shareOf = (plank) => (plank.time + 1) / FALLING_PLANKS.shake;

export function drawStoneWarning(context, { plank, width, terrain }) {
  const progress = shareOf(plank);
  const { grit, chip } = STONE_BREAK_COLORS;
  drawCracks(context, { plank, width, progress });
  drawGrit(context, { plank, width, progress, terrain, depth: DEPTH, grit });
  drawChips(context, { plank, width, progress, chip });
}

// boards about to give way: the cracks are in their own frames (`cracks` of the road's set), and dust and
// splinters come off them
export function drawWoodWarning(context, { plank, width, terrain }) {
  const progress = shareOf(plank);
  const { grit, chip } = WOOD_BREAK_COLORS;
  drawGrit(context, { plank, width, progress, terrain, depth: BOARDS_DEPTH, grit });
  drawChips(context, { plank, width, progress, chip });
}

// the frame of a shaking deck, of a set that has its boards crack
export const crackFrame = (cracks, plank) =>
  cracks[Math.min(cracks.length - 1, Math.floor(shareOf(plank) * cracks.length))];
