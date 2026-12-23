import { BODY_ART } from '../../art/weapon-art.js';

const LEDGE_ROWS = 2;

// a wide beast's own shadow (`shadow`: its colour, how far the sun throws it aside, and how wide and how
// deep each row of it is, the first of them a row up between its feet), closing up as it leaps
function drawWideShadow(painter, { x, shadow, floor, height, shade }) {
  const { color, aside, rows } = shadow;
  painter.use(BODY_ART[color]);
  rows.forEach(([across, alpha], i) => {
    const width = Math.max(6, Math.round(across - height * 0.4));
    painter.alpha(alpha * shade).rect(Math.round(x + aside - width / 2), floor - 1 + i, width, 1);
  });
  painter.alpha(1);
}

// a guardian lion keeps still up on its plinth or its ledge (`ai.held`), where its weight pulls it down
// by less than a pixel a tick before it is held again
function isUpOnLedge({ x, y, ai }, floor) {
  return ai?.held?.x === x && Math.abs(ai.held.y - y) < 1 && y < floor - 1;
}

function drawBeastShadow(painter, fighter, { floor, shade }) {
  const { x, y, def, ai } = fighter;
  if (!isUpOnLedge(fighter, floor)) {
    drawWideShadow(painter, { x, shadow: def.shadow, floor, height: floor - y, shade });

    return;
  }

  // on what it stands on, and no wider than its paws, not on the floor in front
  const [[widest]] = def.shadow.rows;
  const rows = def.shadow.rows.slice(0, LEDGE_ROWS).map(([, alpha]) => [widest, alpha]);
  const shadow = { ...def.shadow, rows };
  drawWideShadow(painter, { x, shadow, floor: ai.held.y, height: 0, shade });
}

// it is fainter the less light falls on him (`shade`)
export function drawShadow(painter, fighter, { floor, shade = 1 }) {
  if (fighter.def?.shadow) {
    drawBeastShadow(painter, fighter, { floor, shade });

    return;
  }

  const height = floor - fighter.y;
  const width = Math.max(6, Math.round(14 * fighter.scale - height * 0.12));
  painter
    .alpha(0.35 * shade)
    .use(BODY_ART.shadow)
    .rect(fighter.x - width / 2, floor, width, 2);
  painter.alpha(1);
}
