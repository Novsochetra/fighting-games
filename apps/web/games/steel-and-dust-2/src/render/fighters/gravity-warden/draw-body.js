import { GRAVITY_WARDEN_COLORS } from '../../../art/warden-colors.js';
import { drawEnemyFrame } from '../enemy-sprites.js';
import { recolouring } from '../recolour.js';

const LAMPS_OUT = recolouring('wardenOut', GRAVITY_WARDEN_COLORS.lampsOut);

// where his eyes are in the poses that need them, [ahead, up, width, height] in units from his feet: one after
// another as they light in his coming, and all of them
const EYES_LIGHT = [
  [19, 63, 6, 4.5],
  [14.5, 66.5, 5, 6],
  [19.5, 68, 5, 7],
];
const EYES = { idle: [14, 62, 12, 14], pull: [12, 78, 11, 13], ko: [20, 44, 12, 12] };
// the frames he is seen in with his lamps out while the fight goes on
const DARK_FRAMES = [
  ['idle', 0],
  ['pull', 1],
];
const WIDE = 90;
const LAMPS_TALL = 68;

function within(painter, { x, y, way }, [ahead, up, width, height], draw) {
  const { context } = painter;
  const near = x + way * ahead;
  context.save();
  context.beginPath();
  context.rect(Math.min(near, near + way * width), y - up - height, width, height);
  context.clip();
  draw();
  context.restore();
}

const lightEyes = (painter, place, { eyes, lay }) =>
  EYES_LIGHT.slice(0, eyes).forEach((eye) => within(painter, place, eye, lay));

// the lamps go out from the hammers up, his eyes the last
function douse(painter, place, { dark, layDark, lay }) {
  const rows = Math.round(LAMPS_TALL * dark);
  within(painter, place, [-WIDE, -2, WIDE * 2, rows + 2], layDark);
  if (dark < 1) {
    within(painter, place, EYES.ko, lay);
  }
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

// `lay` draws him as he is; his lamps out, he is drawn in darker inks where they are
export function drawLitBody(painter, { sheets, at, boss, lay }) {
  const { duel, facing: way } = boss;
  const { eyes, blinks, dark = 0, pose } = duel;
  const place = { x: at.x, y: at.y, way };
  const layDark = () => drawEnemyFrame(painter, sheets, { ...at, recolour: LAMPS_OUT });
  if (eyes !== null) {
    layDark();
    lightEyes(painter, place, { eyes, lay });
    return;
  }

  lay();
  if (blinks) {
    within(painter, place, EYES.pull, layDark);
  }

  if (dark > 0 && pose[0] === 'ko') {
    douse(painter, place, { dark, layDark, lay });
  }
}
