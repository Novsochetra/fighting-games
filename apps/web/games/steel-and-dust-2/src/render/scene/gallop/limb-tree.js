import { FX_COLORS } from '../../../art/fx-colors.js';
import { LIMB, PERCHED } from '../../../data/gallop-fight.js';
import { waysOff } from '../../../sim/gallop/perched.js';
import { drawEnemyFrame } from '../../fighters/enemy-sprites.js';
import { LAKE_SPRITES } from '../../../data/lake-sprites.js';
import { drawFeetFoam } from './foot-foam.js';
import { drawFrameInTheLake } from './in-the-lake.js';
import { drawLimbBirds } from './limb-birds.js';

const { density, anchorY, frameWidth, frameHeight } = LAKE_SPRITES.npLimb;
const TREE = { width: frameWidth / density, over: anchorY / density };
const SUNK = (frameHeight - anchorY) / density;
const TREE_TOP = LIMB.y - TREE.over;
// where its trunk goes into the water, from the limb's tip, and how wide the water breaks there
const FEET = [[143, 68]];
// the twigs that hang under the limb: from its tip, how wide, and the row they end on
const TWIGS = { from: 10, width: 36, foot: 87 };
// its shade on the deck before it: how far ahead of the tip and how long
const SHADE = { ahead: 18, width: 74 };

// the tree stands on the far side of the raft, so it goes by behind it, whole
export function drawLimbTrunk(painter, { gallop, sheets, tick }) {
  if (gallop.limb) {
    const { x } = gallop.limb;
    drawFrameInTheLake(painter.context, sheets, {
      name: 'npLimb',
      x,
      water: LIMB.y,
      sunk: SUNK,
      tick,
    });
    drawFeetFoam(painter, { x, feet: FEET, y: LIMB.y - 1, tick });
  }
}

// what of it lies before the raft and who is on it: all that is higher than the thatch, and the twigs
// under its limb, which are seen to sweep over the straw and then the open deck
export function limbBefore(raft) {
  const [roof] = raft.roofs;
  const rows = roof.y + (raft.bob ?? 0) - TREE_TOP;
  const { foot, ...twigs } = TWIGS;

  return [
    { from: 0, width: TREE.width, top: 0, rows },
    { ...twigs, top: rows, rows: foot - rows },
  ];
}

// whoever is under it on the open deck, or on the thatch, sees it come by its shade
function drawShade(painter, { limb, raft }) {
  const [roof] = raft.roofs;
  const from = limb.x - SHADE.ahead;
  painter.use(FX_COLORS.lakeShade).alpha(0.34);
  for (const deck of [raft, roof]) {
    const left = Math.max(from, deck.x);
    const right = Math.min(from + SHADE.width, deck.x + deck.width);
    if (right > left) {
      painter.rect(Math.round(left), deck.y + (raft.bob ?? 0), Math.round(right - left), 2);
    }
  }

  painter.alpha(1);
}

export function perchedLook({ gallop, raft, tick }, sitting) {
  const { waits, gathers } = PERCHED.looks[sitting.kind];
  const look = waysOff(gallop, raft, sitting) < PERCHED.gathers ? gathers : waits;
  const [id, strip, frames, ticks] = look;

  return { id, frame: [strip, frames[Math.floor(tick / ticks) % frames.length]] };
}

function drawPerched(painter, look) {
  const { gallop, enemySheets } = look;
  for (const sitting of gallop.perched) {
    const { id, frame } = perchedLook(look, sitting);
    if (enemySheets?.ready[id]) {
      const { along, up } = sitting;
      const place = { x: Math.round(gallop.limb.x + along), y: LIMB.y - up, facing: -1 };
      drawEnemyFrame(painter, enemySheets, { id, frame, ...place });
    }
  }
}

function drawLimbBefore(context, { gallop: { limb }, raft, sheets }) {
  if (!sheets?.ready.npLimb) {
    return;
  }

  const left = Math.round(limb.x);
  for (const { from, width, top, rows } of limbBefore(raft)) {
    context.drawImage(
      sheets.images.npLimb,
      ...[from, top, width, rows].map((side) => side * density),
      ...[left + from, TREE_TOP + top, width, rows],
    );
  }
}

export function drawLimb(painter, look) {
  const { gallop, raft } = look;
  if (gallop.limb) {
    drawShade(painter, { limb: gallop.limb, raft });
    drawPerched(painter, look);
    drawLimbBefore(painter.context, look);
    drawLimbBirds(painter, look);
  }
}
