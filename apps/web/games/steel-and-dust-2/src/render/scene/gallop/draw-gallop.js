import { VIEW_WIDTH } from '../../../config.js';
import { raftOf } from '../../../sim/gallop/index.js';
import { drawAfloat } from './afloat.js';
import { drawLoose } from './buffalo.js';
import { drawClimbers } from './climbers.js';
import { drawCover } from './cover.js';
import { drawPiece, drawPieceInTheLake } from './dress-pieces.js';
import { drawSandbar } from './egrets.js';
import { drawFarHorse } from './far-horse.js';
import { drawFeetFoam } from './foot-foam.js';
import { drawFronts } from './fronts.js';
import { drawHorseMirror } from './horse.js';
import { drawLight } from './light.js';
import { passersIn } from './passers.js';
import { drawPlungeFoam, drawPlunges } from './plunges.js';
import { drawLeaving } from './pullers.js';
import { drawStranded, drawTosses } from './people.js';
import { drawLimb, drawLimbTrunk } from './limb-tree.js';
import { drawBowWave, drawStreaks, drawWake } from './speed-water.js';
import { drawFalseNaga, drawLeaps } from './swimmers.js';

const MARGIN = 60;
// a body that goes in at this row or nearer lies before the heroes' own raft
const NEAR = 190;

function drawPassers(painter, { gallop, raft, pieces, cameraX, tick }) {
  const span = { from: cameraX - MARGIN, to: cameraX + VIEW_WIDTH + MARGIN };
  for (const { name, x, water, sunk, feet } of passersIn(gallop, raft, span)) {
    const place = { name, x, water, sunk, tick };
    if (feet) {
      drawPieceInTheLake(painter.context, pieces, place);
      drawFeetFoam(painter, { x, feet, y: water, tick });
    } else {
      drawPiece(painter.context, pieces, { ...place, y: water + sunk });
    }
  }
}

function drawBehind(painter, look) {
  drawCover(painter, look);
  drawPassers(painter, look);
  drawSandbar(painter, look);
  drawStranded(painter, look);
  drawLoose(painter, look);
  drawLeaps(painter.context, look);
  drawLimbTrunk(painter, look);
  drawAfloat(painter, look);
  drawPlunges(painter, look);
}

// before the road is drawn, so all that stands on that is over it
function drawOnTheLake(painter, look) {
  drawLight(painter, look);
  drawLeaving(painter, look);
}

function drawFront(painter, look) {
  if (look.gallop.horse.mode !== 'going') {
    drawHorseMirror(painter, look);
  }

  const { run } = look.gallop;
  drawStreaks(painter, { ...look, run });
  drawWake(painter, { ...look, run });
  drawBowWave(painter, { ...look, run });
  drawClimbers(painter, look);
  drawPlungeFoam(painter, look, (y) => y >= NEAR);
  drawLimb(painter, look);
  drawTosses(painter, look);
  drawFronts(painter, look);
}

// `far` lies among the scenery's own layers, on the screen (draw-scene.js), and `floor` between the
// lake's floor and what stands on it (clear-water/draw-clear.js)
const PLANES = {
  far: drawFarHorse,
  lake: drawOnTheLake,
  floor: drawFalseNaga,
  behind: drawBehind,
  front: drawFront,
};

export function drawGallop(painter, { game, view, backdrop, cameraX }, plane) {
  const { gallop } = game;
  const raft = gallop && raftOf(game);
  const { from, to } = gallop?.lake ?? {};
  if (!raft || to + VIEW_WIDTH < cameraX || from - VIEW_WIDTH * 2 > cameraX) {
    return;
  }

  PLANES[plane](painter, {
    gallop,
    raft,
    effects: game.effects,
    sheets: view.lakeSheets,
    enemySheets: view.enemySheets,
    pieces: backdrop?.tiles?.dress,
    cameraX,
    tick: game.tickCount,
  });
}

export function onTheSwell(painter, game, draw) {
  const bob = game.gallop ? (raftOf(game)?.bob ?? 0) : 0;
  if (!bob) {
    draw();
    return;
  }

  painter.context.save();
  painter.context.translate(0, bob);
  draw();
  painter.context.restore();
}
