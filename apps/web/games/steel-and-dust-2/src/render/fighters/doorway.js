import { drawGate } from '../scene/props/bc-gate.js';
import { drawPropSprite } from '../scene/props/prop-sprites.js';
import { clipAtFarJamb, sideDoorway, stepRise } from './side-door.js';

// reaches past anything on the road, so a cut along a doorway's sides holds all of the hero below it
const FAR = 2000;
const UNSEEN = new Set(['wait', 'gone']);

// a hero fading into a door's dark or out of it: everything it draws is drawn that much fainter, the
// shades it lays on its own way included
function drawFaded(painter, shown, draw) {
  if (shown >= 1) {
    draw();
    return;
  }

  const { alpha } = painter;

  painter.alpha = (value) => alpha(value * shown);
  painter.alpha(1);

  try {
    draw();
  } finally {
    painter.alpha = alpha;
    alpha(1);
  }
}

// how much of the hero shows on the way through a door's dark
export function shownInDoorway(game, fighter) {
  const run = fighter === game.player ? game.gateRun : null;
  if (!run || (!run.inDoorway && !UNSEEN.has(run.phase))) {
    return 1;
  }

  return UNSEEN.has(run.phase) ? 0 : run.alpha;
}

// a hero on a door's steps or its porch is drawn that much higher than the road it stands on
function drawLifted(painter, lift, draw) {
  const rise = Math.round(lift ?? 0);

  if (!rise) {
    draw();
    return;
  }

  const { context } = painter;

  context.save();
  context.translate(0, -rise);

  try {
    draw();
  } finally {
    context.restore();
  }
}

// the run up to the hole is in the open, so the hero fades only once in it
function drawUpSideDoor(painter, { game, fighter, doorway }, draw) {
  const { context } = painter;
  const { phase, alpha, runUpFrom } = game.gateRun;

  context.save();
  context.translate(0, -stepRise(doorway, { x: fighter.x, runUpFrom }));
  clipAtFarJamb(context, doorway, { heroSide: true });
  drawFaded(painter, phase === 'enter' ? alpha : 1, draw);
  context.restore();
}

export function drawInDoorway(painter, { game, fighter }, draw) {
  const doorway = sideDoorway(game, fighter);

  if (doorway) {
    drawUpSideDoor(painter, { game, fighter, doorway }, draw);
    return;
  }

  const run = game.gateRun;

  if (fighter !== game.player || !run) {
    draw();
    return;
  }

  if (!run.inDoorway) {
    drawLifted(painter, run.lift, draw);
    return;
  }

  if (UNSEEN.has(run.phase) || run.alpha <= 0) {
    return;
  }

  drawInHole(painter, run, draw);
}

// only what is in the door's hole and below it shows, where the door's rubble, drawn again over
// the hero, hides the feet; a hole seen from the side is too narrow to cut the hero to, so a hero
// coming out of one fades in whole in front of it
function drawInHole(painter, run, draw) {
  const lifted = () => drawLifted(painter, run.lift, draw);

  if (run.doorway.side) {
    drawFaded(painter, run.alpha, lifted);
    return;
  }

  const { x, y, width } = run.doorway.opening;
  const { context } = painter;

  context.save();
  context.beginPath();
  context.rect(x, y, width, FAR);
  context.clip();
  drawFaded(painter, run.alpha, lifted);
  context.restore();
}

// a hero in a door's hole is in the door, so the door is drawn again over it, all but its painted
// black hole, in front of which the hero fades
export function drawWallOverHero(painter, { game, sheets }) {
  const sideDoor = sideDoorway(game, game.player);

  if (sideDoor) {
    painter.context.save();
    clipAtFarJamb(painter.context, sideDoor, { heroSide: false });
    drawPropSprite(painter, sheets, sideDoor.wall);
    painter.context.restore();
    return;
  }

  const run = game.gateRun;

  if (!run?.inDoorway || !run.doorway.dark || run.doorway.side) {
    return;
  }

  const { wall, opening } = run.doorway;
  const { x, y, width, height } = opening;
  const { context } = painter;

  context.save();
  context.beginPath();
  context.rect(x - FAR, y - FAR, FAR * 2, FAR * 2);
  context.rect(x, y, width, height);
  context.clip('evenodd');
  drawPropSprite(painter, sheets, wall);
  drawGate(painter, { game, sheets, props: [wall] });
  context.restore();
}
