import { HIVE_TITAN_COLORS } from '../../../art/hive-titan-colors.js';
import { VIEW_WIDTH } from '../../../config.js';
import { FX_SPRITES } from '../../../data/fx-sprites.js';
import { RINGS } from '../../../data/enemies/hive-titan-beats.js';
import { lerp, shareOver, smoothstep } from '../../../lib/math.js';
import { shareOf } from '../../../sim/bosses/hive-titan/duel.js';
import { END } from '../../../sim/bosses/hive-titan/end.js';
import { GONG_UP } from '../../../sim/bosses/hive-titan/gongs.js';
import {
  ellipseRows,
  fillRows,
  fineRect,
  flicker,
  inLight,
  ringRows,
} from '../../fx/fine-pixels.js';
import { drawFxFrame } from '../../fx/fx-sheets.js';

// where the black sun stands on the screen, whatever the camera does
const SUN = { x: 118, y: 68 };
const TRAIL = 14;
const TRAIL_STEP = 0.022;
const SOUND_LASTS = 46;
const SOUND_SPEED = 7;
const SOUND_RINGS = [0, 9, 18];

const wayOf = ({ from, to, share, high }) => ({
  x: lerp(from.x, to.x, share),
  y: lerp(from.y, to.y, share) - Math.sin(share * Math.PI) * high,
});

function drawBead(painter, sheets, { way, share, time, scale = 1 }) {
  const { context } = painter;
  const at = wayOf({ ...way, share });
  inLight(context, () => {
    context.fillStyle = HIVE_TITAN_COLORS.sun;
    for (const [half, alpha] of [
      [26, 0.07],
      [18, 0.12],
      [11, 0.24],
    ]) {
      painter.alpha(alpha);
      fillRows(context, { ...at, rows: ellipseRows(half * scale, half * scale) });
    }
  });

  for (let i = 1; i <= TRAIL; i++) {
    const behind = wayOf({ ...way, share: Math.max(0, share - i * TRAIL_STEP) });
    const size = i < 5 ? 2 : 1;
    painter.alpha(1 - i / (TRAIL + 1));
    context.fillStyle = HIVE_TITAN_COLORS.ring[i < 4 ? 3 : 2];
    fineRect(context, {
      x: behind.x + (flicker(i, time >> 1) - 0.5) * i * 0.7,
      y: behind.y + (flicker(i + 30, time >> 1) - 0.5) * i * 0.7,
      width: size,
      height: size,
    });
  }

  painter.alpha(1);
  const { frames, ticks } = FX_SPRITES.hiveTitanBead;
  drawFxFrame(painter, sheets, {
    name: 'hiveTitanBead',
    frame: Math.floor(time / ticks) % frames,
    ...at,
    scale,
  });
}

const sunAt = (cameraX) => ({ x: cameraX + SUN.x, y: SUN.y });
const mouthOf = ({ face }) => ({ x: face.x, y: face.y });

export function drawSwallowed(painter, { duel, sheets, cameraX }) {
  const act = duel.acts.find(({ kind }) => kind === 'rings');
  if (!act || act.age < RINGS.rise || act.age >= RINGS.swallow) {
    return;
  }

  const share = shareOf(act, RINGS.rise, RINGS.swallow) ** 1.6;
  const way = { from: sunAt(cameraX), to: mouthOf(duel), high: 14 };
  drawBead(painter, sheets, { way, share, time: duel.time, scale: 0.75 });
}

export function drawGivenSun(painter, { boss, sheets, cameraX }) {
  const { duel, yielding } = boss;
  const time = yielding?.time ?? 0;
  if (time < END.bead || time >= END.lands) {
    return;
  }

  const share = smoothstep(shareOver([END.sun, END.lands], time));
  const way = { from: mouthOf(duel), to: sunAt(cameraX), high: 22 };
  const grown = shareOver([END.bead, END.sun], time);
  drawBead(painter, sheets, { way, share, time: duel.time, scale: grown < 0.5 ? 0.5 : 1 });
}

export function drawSound(painter, { duel }) {
  const { context } = painter;
  for (const gong of duel.gongs) {
    const age = gong.struckAt === null || gong.dull ? SOUND_LASTS : duel.time - gong.struckAt;
    for (const [i, late] of SOUND_RINGS.entries()) {
      const radius = (age - late) * SOUND_SPEED;
      if (radius > 6 && age < SOUND_LASTS && radius < VIEW_WIDTH) {
        const at = { x: gong.x, y: duel.floor - GONG_UP };
        painter.alpha((1 - age / SOUND_LASTS) * (0.9 - i * 0.2));
        context.fillStyle = HIVE_TITAN_COLORS.ring[2];
        fillRows(context, { ...at, rows: ringRows(radius, radius * 0.8, 3 - i) });
        context.fillStyle = HIVE_TITAN_COLORS.ring[3];
        fillRows(context, { ...at, rows: ringRows(radius - 1.5, radius * 0.8 - 1.5, 1) });
      }
    }
  }

  painter.alpha(1);
}
