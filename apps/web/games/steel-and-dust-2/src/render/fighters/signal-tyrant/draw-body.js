import { SIGNAL_TYRANT_COLORS } from '../../../art/tyrant-colors.js';
import { drawEnemyFrame } from '../enemy-sprites.js';
import { recolouring } from '../recolour.js';

const LAMPS_OUT = recolouring('tyrantOut', SIGNAL_TYRANT_COLORS.lampsOut);
const WIDE = 110;
const TALL = 150;
// how high the last of his lamps is in the poses he lights up and goes out in
const LAMPS_TALL = { leap: 94, ko: 70, hurt: 116 };
const COILS = 3;
// the coils of his cannon as he aims, from the inmost out: [ahead, up, width, height] in units from his feet
const COIL = { ahead: 13, up: 36, wide: 5, tall: 18, mouth: 13 };
// the frames he is seen in with his lamps out while the fight goes on
const DARK_FRAMES = [
  ['leap', 1],
  ['leap', 2],
  ['shot', 0],
];

function within(painter, { x, y, way }, [ahead, up, width, height], draw) {
  if (width <= 0 || height <= 0) {
    return;
  }

  const { context } = painter;
  const near = x + way * ahead;
  context.save();
  context.beginPath();
  context.rect(Math.min(near, near + way * width), y - up - height, width, height);
  context.clip();
  draw();
  context.restore();
}

// a copy in other inks takes a moment to make: made before he comes, unseen, it holds up no blow later
export function readyDarkLamps(painter, sheets, { at, time }) {
  const frame = DARK_FRAMES[time - 2];
  if (frame) {
    painter.alpha(0);
    drawEnemyFrame(painter, sheets, { ...at, frame, recolour: LAMPS_OUT });
    painter.alpha(1);
  }
}

// the coils that do not burn yet are dark, and so is the mouth till the last of them does
function darkenCoils(painter, place, { coils, layDark }) {
  const { ahead, up, wide, tall, mouth } = COIL;
  const from = ahead + coils * wide;
  const width = (COILS - coils) * wide + (coils < COILS ? mouth : 0);
  within(painter, place, [from, up, width, tall], layDark);
}

// `lay` draws him as he is; where his lamps are out he is drawn over in darker inks
export function drawLitBody(painter, { sheets, at, boss, lay }) {
  const { duel, facing: way } = boss;
  const { lit, pose, coils } = duel;
  const place = { x: at.x, y: at.y, way };
  const layDark = () => drawEnemyFrame(painter, sheets, { ...at, recolour: LAMPS_OUT });
  lay();
  if (lit !== null && lit < 1) {
    const row = Math.round((LAMPS_TALL[pose[0]] ?? TALL) * lit);
    within(painter, place, [-WIDE, row, WIDE * 2, TALL - row], layDark);
  }

  if (pose[0] === 'shot' && pose[1] === 0) {
    darkenCoils(painter, place, { coils, layDark });
  }
}
