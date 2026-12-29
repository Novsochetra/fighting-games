import { risenFor } from '../../sim/bosses/rising.js';
import { drawCarrier } from './carrier.js';
import { drawSinking } from './raft-sinks.js';
import { isDrawable } from './ride-art.js';

const FALLS = 0.34;
// what is left of its ropes comes down after it
const TRAILS = 18;

// the dust it sends up: the sheet's cells, the row of a cell it stands on, the ticks each is held; it
// grows through the first row's cells and thins out through the third's
const DUST = { wide: 128, tall: 64, foot: 58, ticks: 3, grows: 8, thins: 12, comes: 10 };

// how many ticks ago the platform began to give way: under 0 while it still hangs there, and for good
// once the boss who shook it loose has come
export function gaveWay(game, { after }) {
  if (game.stage.waveIndex < 0) {
    return -1;
  }

  if (game.boss?.duel) {
    return game.boss.duel.time - after;
  }

  if (game.boss?.def.surfaces) {
    return risenFor(game.boss) - after;
  }

  return game.stage.spawnQueue.length > 0 ? -1 : Infinity;
}

export function fallenRows(time, { creaks }) {
  if (time < 0) {
    return 0;
  }

  return time < creaks ? Math.floor(time / 9) : Math.round(2 + FALLS * (time - creaks) ** 2);
}

function drawPicture(painter, { piece, spot }) {
  if (isDrawable(piece)) {
    const { image } = piece;
    const left = Math.round(spot.x + (spot.width - image.width) / 2);
    painter.context.drawImage(image, left, spot.floor);
  }
}

function drawPlatform(painter, { game, art, spot, rows, loose, halo, fx, colors }) {
  const { carrier } = art;
  const floor = spot.floor + rows;
  const skyY = loose ? floor - carrier.top - TRAILS : carrier.ropeTop;
  const look = { lamp: true, progress: 0, tick: game.tickCount, skyY, halo, fx };

  drawCarrier(painter, { carrier, spot: { ...spot, floor }, look, colors });
}

// the cell of the dust `age` ticks after it began to rise, its column and its row; null before and after
export function dustCell(age) {
  const step = Math.floor(age / DUST.ticks);
  if (step < 0 || step >= DUST.grows + DUST.thins) {
    return null;
  }

  return step < DUST.grows ? [step, 0] : [step - DUST.grows, 2];
}

function drawDust(painter, { piece, spot, age }) {
  const cell = dustCell(age);
  if (!cell || !isDrawable(piece)) {
    return;
  }

  const { wide, tall, foot } = DUST;
  const [column, row] = cell;
  const left = Math.round(spot.x + (spot.width - wide) / 2);
  const from = [column * wide, row * tall, wide, tall];
  painter.context.drawImage(piece.image, ...from, left, spot.floor - foot, wide, tall);
}

// a hoist that `drops` stands in its well behind the paving's edge till the boss comes, then falls back
// down it, so nothing stands before the zone's scene in the fight; true once this has drawn it
export function drawHoistDown(painter, { game, art, spot, halo, fx, colors }) {
  const drops = art?.carrier?.drops;
  if (!drops) {
    return false;
  }

  const time = gaveWay(game, drops);
  const rows = fallenRows(time, drops);
  drawPicture(painter, { piece: art.opening.shaft, spot });
  if (rows < drops.rows) {
    drawPlatform(painter, { game, art, spot, rows, loose: time >= drops.creaks, halo, fx, colors });
  }

  drawDust(painter, { piece: fx?.[drops.dust], spot, age: time - drops.creaks - DUST.comes });
  drawPicture(painter, { piece: art.carrier.lip, spot });

  return true;
}

export const drawGoingDown = (painter, going) =>
  drawSinking(painter, going) || drawHoistDown(painter, going);
