import { COLORS } from '../../art/colors.js';
import { FX_COLORS } from '../../art/fx-colors.js';
import { GYRO } from '../../data/lake-hazards.js';
import { drawLakeFrame } from '../scene/lake-sprites.js';

// the flash is quick and the smoke hangs: the tick each frame ends on
const BLAST_FRAME_ENDS = [3, 7, 13, 20, 27, 34];

export function blastFrame(time) {
  const frame = BLAST_FRAME_ENDS.findIndex((end) => time < end);

  return frame < 0 ? BLAST_FRAME_ENDS.length - 1 : frame;
}

function gyroFacing(gyro) {
  if (gyro.state !== 'downed') {
    return gyro.direction;
  }

  return (gyro.time >> 2) & 1 ? 1 : -1;
}

// the bomb is dark iron against a dark sky: its fuse spits a spark so the eye finds it falling
function drawFuse(painter, { bomb, facing, tick }) {
  const x = Math.round(bomb.x + facing * 5);
  const y = Math.round(bomb.y - 9);
  const lit = (tick >> 2) & 1;

  painter.use(lit ? COLORS.gold : FX_COLORS.dangerLight).rect(x - 1, y - 1, 3, 3);
  painter.use(FX_COLORS.sunWhite).rect(x, y, 1, 1);
}

function drawGyro(context, sheets, gyro) {
  const frame = Math.floor(gyro.time / GYRO.rotorTicks) % 3;
  const bob = gyro.state === 'flying' ? Math.round(Math.sin(gyro.time * 0.08) * 2) : 0;

  drawLakeFrame(context, sheets, {
    name: gyro.hits > 0 || gyro.state !== 'flying' ? 'gyroHit' : 'gyro',
    frame,
    x: gyro.x,
    y: gyro.y + bob,
    facing: gyroFacing(gyro),
  });
}

export function drawLakeRaid(painter, { game, sheets }) {
  const raid = game.lakeRaid;
  if (!raid) {
    return;
  }

  const context = painter.context;
  for (const bomb of raid.bombs) {
    const facing = bomb.vx < 0 ? -1 : 1;
    drawLakeFrame(context, sheets, { name: 'bomb', x: bomb.x, y: bomb.y, facing });
    drawFuse(painter, { bomb, facing, tick: game.tickCount });
  }

  if (raid.gyro) {
    drawGyro(context, sheets, raid.gyro);
  }

  for (const blast of raid.blasts) {
    drawLakeFrame(context, sheets, {
      name: 'blast',
      frame: blastFrame(blast.time),
      x: blast.x,
      y: blast.y - 10,
    });
  }
}
