import { FX_SPRITES, WORLD_SIZE } from '../../data/fx-sprites.js';
import { KING_WAVE } from '../../sim/hazards/pressure-king-wave.js';
import { drawFxFrame, drawFxLoop } from './fx-sheets.js';

// the tick each frame of the column begins on, from the one it strikes on: the last of the sign is that it shoots up, it is
// whole for as long as it strikes, and gone with the joint
const COLUMN_FROM = [-5, -2, 0, 5, 10, 17];
const PUFF = { lasts: 30, apart: 10, climbs: 1.7 };

const whole = ({ x, y }) => ({ x: Math.round(x), y: Math.round(y), scale: WORLD_SIZE });

export const columnFrame = (since) => COLUMN_FROM.filter((from) => since >= from).length - 1;

export function drawSteamColumn(painter, sheets, { x, floor, time, blowsIn }) {
  const since = time - blowsIn;
  if (since < COLUMN_FROM[0]) {
    return;
  }

  const at = whole({ x, y: floor });
  drawFxFrame(painter, sheets, { ...at, name: 'kingSteamColumn', frame: columnFrame(since) });
}

// the puffs over one valve, the oldest first: each swells and thins as it climbs, and `steams` is how much of the
// way up they still come
export function puffsOver({ x, y, time, steams }) {
  const { frames } = FX_SPRITES.kingPuff;
  const puffs = [];
  for (let age = (time % PUFF.apart) + PUFF.lasts - PUFF.apart; age >= 0; age -= PUFF.apart) {
    const share = age / PUFF.lasts;
    if (share <= steams) {
      puffs.push({ x, y: y - age * PUFF.climbs, frame: Math.floor(share * frames) });
    }
  }

  return puffs;
}

export function drawTankPuffs(painter, sheets, valve) {
  for (const { frame, ...at } of puffsOver(valve)) {
    drawFxFrame(painter, sheets, { ...whole(at), name: 'kingPuff', frame });
  }
}

// thrown up once: nothing of it is left after its last frame
export function drawKingSplash(painter, sheets, { x, y, since, facing }) {
  const { frames, ticks } = FX_SPRITES.kingSplash;
  const frame = Math.floor(since / ticks);
  if (frame >= 0 && frame < frames) {
    drawFxFrame(painter, sheets, { ...whole({ x, y }), name: 'kingSplash', frame, facing });
  }
}

// painted running to the left; it starts and ends in a splash
export function drawWaveStrip(painter, sheets, { x, y, from, time, direction, sinksAt }) {
  const facing = -direction;
  drawKingSplash(painter, sheets, { x: from, y, since: time, facing });
  drawKingSplash(painter, sheets, { x, y, since: time - sinksAt, facing });
  if (time < sinksAt + KING_WAVE.sinks / 4) {
    drawFxLoop(painter, sheets, { ...whole({ x, y }), name: 'kingWave', time, facing });
  }
}
