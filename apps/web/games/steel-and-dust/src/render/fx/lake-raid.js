import { GYRO } from '../../data/lake-hazards.js';
import { drawLakeFrame } from '../scene/lake-sprites.js';

const BLAST_TICKS_PER_FRAME = 4;

function gyroFacing(gyro) {
  if (gyro.state !== 'downed') {
    return gyro.direction;
  }

  return (gyro.time >> 2) & 1 ? 1 : -1;
}

function drawGyro(context, sheets, gyro) {
  const frame = Math.floor(gyro.time / GYRO.rotorTicks) % 3;
  const bob = gyro.state === 'flying' ? Math.round(Math.sin(gyro.time * 0.08) * 2) : 0;

  drawLakeFrame(context, sheets, {
    name: 'gyro',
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
    drawLakeFrame(context, sheets, {
      name: 'bomb',
      x: bomb.x,
      y: bomb.y,
      facing: bomb.vx < 0 ? -1 : 1,
    });
  }

  if (raid.gyro) {
    drawGyro(context, sheets, raid.gyro);
  }

  for (const blast of raid.blasts) {
    const frame = Math.min(3, Math.floor(blast.time / BLAST_TICKS_PER_FRAME));
    drawLakeFrame(context, sheets, { name: 'blast', frame, x: blast.x, y: blast.y - 10 });
  }
}
