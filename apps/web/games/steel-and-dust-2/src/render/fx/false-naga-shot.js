import { FX_COLORS } from '../../art/fx-colors.js';
import { FX_SPRITES } from '../../data/fx-sprites.js';
import { SHOT_FLIES, shotAt } from '../../sim/hazards/false-naga-shots.js';
import { drawPuddle, drawTell } from './false-naga-tell.js';
import { drawFxFrame } from './fx-sheets.js';

const LOOKS = 4;
// it falls once it goes down this much faster than along
const STEEP = 0.6;

function frameAt(shot) {
  const [now, next] = [0, 1].map((later) => shotAt({ ...shot, time: shot.time + later - 1 }));
  const falls = next.y - now.y > STEEP * Math.abs(next.x - now.x);
  const step = Math.floor(shot.time / FX_SPRITES.falseNagaShot.ticks);
  const look = step === 0 ? 0 : 1 + ((step - 1) % (LOOKS - 1));

  return falls ? LOOKS + look : look;
}

// how long ago each of the drops behind a shot left it
const LOST = [4, 7, 10, 13];

export function drawShotMark(painter, shot, sheets) {
  if (shot.time < SHOT_FLIES) {
    const { x, y, isOnSlab } = shot;
    drawTell(painter, sheets, { x, y, time: shot.time - SHOT_FLIES, isDry: isOnSlab });
  } else if (!shot.isOnSlab) {
    drawPuddle(painter, sheets, shot);
  }
}

function drawLostDrops(painter, shot) {
  painter.use(FX_COLORS.jadeFoam);
  for (const since of LOST) {
    const { x, y } = shotAt({ ...shot, time: Math.max(0, shot.time - since) });
    if (shot.time >= since) {
      painter.rect(x + (since % 5) - 2, y + Math.round(since * since * 0.09), 1, since < 9 ? 2 : 1);
    }
  }
}

export function drawShot(painter, shot, sheets) {
  if (shot.time < 0 || shot.time >= SHOT_FLIES) {
    return;
  }

  drawLostDrops(painter, shot);
  drawFxFrame(painter, sheets, {
    name: 'falseNagaShot',
    frame: frameAt(shot),
    ...shotAt(shot),
    facing: shot.x < shot.from.x ? -1 : 1,
  });
}
