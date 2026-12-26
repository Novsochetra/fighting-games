import { BOAT_KINDS } from '../../../data/boats.js';
import { BALAHA } from '../../../data/gallop-run.js';
import { isConvoy } from '../../../sim/hazards/boat-motion.js';
import { drawLakeFrame } from '../lake-sprites.js';
import { drawTowing } from './buffalo.js';
import { drawBalaha } from './horse.js';
import { drawPrints } from './prints.js';
import { drawRaidersWash } from './raiders-wash.js';
import { drawThatchSway } from './thatch.js';

const LAMP_TICKS = 7;

const lampSwing = ({ horse, run }, tick) =>
  Math.floor(run.speed > 0 ? horse.gait : tick / LAMP_TICKS) % 8;

function drawLamp(painter, { gallop, raft, sheets, tick }) {
  const { lamp, deckLeft, topY } = BOAT_KINDS[raft.kind];
  const [x, y] = lamp;
  drawLakeFrame(painter.context, sheets, {
    name: 'npRaftLamp',
    frame: lampSwing(gallop, tick),
    x: raft.x - deckLeft + x,
    y: raft.y + (raft.bob ?? 0) - topY + y,
  });
}

function drawRunning(painter, look) {
  const { prints } = look.gallop;
  const { sheets } = look;
  drawPrints(painter.context, { prints, sheets, kind: 'ring' });
  drawBalaha(painter, look);
  drawPrints(painter.context, { prints, sheets, kind: 'spray' });
}

function drawRaft(painter, look, image) {
  const { deckLeft, topY, density } = BOAT_KINDS[look.raft.kind];
  const raft = { ...look.raft, deckLeft, topY, density };
  drawThatchSway(painter.context, { ...look, raft, image });
  drawLamp(painter, look);
}

const isBehindTheRoad = ({ mode, clock }) => mode === 'going' && clock >= BALAHA.clears;

// he leaves over the lake behind the road, and all that stands on it goes before him
export function drawLeaving(painter, look) {
  if (isBehindTheRoad(look.gallop.horse)) {
    drawRunning(painter, look);
  }
}

export function drawPullers(painter, { game, boats, raiders, sheets, boatSheets, cameraX, tick }) {
  const { gallop } = game;
  if (raiders) {
    if (gallop) {
      drawRaidersWash(painter, { boats, gallop, sheets, cameraX, tick });
    }

    drawTowing(painter, { boats, sheets, tick });

    return;
  }

  const raft = gallop && game.boats.find(isConvoy);
  if (raft) {
    const look = { gallop, raft, sheets, cameraX, tick };
    drawRaft(painter, look, boatSheets.ready[raft.kind] && boatSheets.images[raft.kind]);
    if (!isBehindTheRoad(gallop.horse)) {
      drawRunning(painter, look);
    }
  }
}
