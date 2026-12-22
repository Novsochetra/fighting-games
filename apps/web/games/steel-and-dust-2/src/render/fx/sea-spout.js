import { FX_COLORS } from '../../art/fx-colors.js';
import { clamp, hashInt } from '../../lib/math.js';

const RISE = 6;
const HOLD = 14;
const FALL = 10;
const TALL = 34;
const HALF = 5;

export function spoutHeight(time) {
  if (time < RISE) {
    return Math.round((TALL * (time + 1)) / RISE);
  }

  const falling = time - RISE - HOLD;

  return falling < 0 ? TALL : Math.round(clamp(TALL * (1 - falling / FALL), 0, TALL));
}

// a boss of another water (`fxStyle`) throws up his own
const waterOf = ({ style = 'sea' }) => FX_COLORS[`${style}Spout`];

const halfAt = (share, wobble) => Math.max(1, Math.round(HALF * (1 - share * 0.5) + wobble));

function drawColumn(painter, { x, y, height, time, water }) {
  const [foam, glow, body] = water;
  for (let row = 0; row < height; row++) {
    const wobble = Math.sin(row * 0.55 + time * 0.8 + x) * 0.8;
    const width = halfAt(row / height, wobble);
    const left = Math.round(x - width);
    const across = Math.max(2, Math.round(width * 2));

    painter
      .alpha(0.7)
      .use(body)
      .rect(left, y - row - 1, across, 1);
    painter
      .alpha(0.85)
      .use(glow)
      .rect(left + 1, y - row - 1, Math.max(1, across - 3), 1);

    if ((row + time) % 5 < 3) {
      painter
        .alpha(0.9)
        .use(foam)
        .rect(left + 1, y - row - 1, 1, 1);
    }
  }
}

function drawCrown(painter, { x, top, time, water }) {
  const [foam, glow] = water;
  const spill = Math.min(4, Math.floor(time / 3));

  painter
    .alpha(1)
    .use(foam)
    .rect(x - 2, top - 3, 4, 1);
  painter.rect(x - 3, top - 2, 6, 2);
  painter.use(glow).rect(x - 4, top, 8, 1);
  painter.use(foam);
  painter.rect(x - 4 - spill, top + spill, 2, 2);
  painter.rect(x + 2 + spill, top + spill, 2, 2);
  painter.rect(x - 2 - spill * 2, top + spill * 2 + 3, 1, 1);
  painter.rect(x + 1 + spill * 2, top + spill * 2 + 3, 1, 1);
}

// where a spout meets the deck the water spreads out in a broken skirt of foam: laid column by
// column, some left out, each one or two rows, foam and glow mixed, the outer ones falling away as
// drops, so it never reads as a bar
function drawFoot(painter, { x, y, time, water }) {
  const [foam, glow] = water;
  const spread = 7 + Math.min(4, time >> 2);
  for (let i = -spread; i < spread; i++) {
    const seed = hashInt(x + i + (time >> 2));
    if (seed % 4 !== 0) {
      const outer = Math.abs(i + 0.5) > spread - 3;
      const rows = outer ? 1 : 1 + ((seed >> 3) % 2);
      const color = (seed >> 5) % 3 ? foam : glow;
      painter.alpha(color === foam ? 0.9 : 0.6).use(color);
      painter.rect(x + i, y - rows - (outer ? 1 + ((seed >> 7) % 2) : 0), 1, rows);
    }
  }
}

export function drawSeaSpout(painter, spike) {
  const height = spoutHeight(spike.time);
  if (height <= 0) {
    return;
  }

  const { x, y, time } = spike;
  const water = waterOf(spike);
  drawColumn(painter, { x, y, height, time, water });
  drawFoot(painter, { x, y, time, water });
  drawCrown(painter, { x, top: y - height, time, water });
  painter.alpha(1);
}

const CREST_LIFE = 24;
const CREST_LOW = 20;

// a speck of the splash, the same on every play of the same tick
const speck = (x, row, time) => hashInt(x * 7919 + row * 131 + time * 31) % 100;

function drawFan(painter, { x, y, height, time, lean, water }) {
  const [foam, glow, body] = water;
  for (let row = 0; row < height; row++) {
    const share = row / height;
    const middle = Math.round(x + lean * share * 5 + Math.sin(row * 0.6 + time * 0.9) * 0.8);
    const half = Math.round(1 + 4 * share * share);
    const top = y - row - 1;
    const broken = share > 0.6 && speck(x, row, time) < 45;
    if (!broken) {
      painter
        .alpha(0.45)
        .use(body)
        .rect(middle - half - 1, top, half * 2 + 2, 1);
      painter
        .alpha(0.7)
        .use(glow)
        .rect(middle - half + 1, top, Math.max(1, half * 2 - 2), 1);
    }

    if (share > 0.5 && speck(row, x, time) < 30) {
      painter
        .alpha(0.95)
        .use(foam)
        .rect(middle - half + (speck(time, row, x) % (half * 2 + 1)), top, 1, 1);
    }
  }

  drawSpray(painter, { x: x + lean * 5, top: y - height, time, foam });
}

function drawSpray(painter, { x, top, time, foam }) {
  const fall = Math.min(8, time >> 1);
  painter.alpha(0.9).use(foam);
  for (let drop = 0; drop < 6; drop++) {
    const side = drop % 2 ? 1 : -1;
    const out = 2 + ((drop * 3 + fall) % 7);
    const down = (drop >> 1) * 3 + Math.round((fall * fall) / 10) - 3;
    painter.rect(Math.round(x + side * out), top + down, 1, drop < 2 ? 2 : 1);
  }
}

export function drawSprayCrest(painter, wave) {
  const water = waterOf(wave);
  const fresh = 1 - clamp(wave.time / CREST_LIFE, 0, 1);
  for (let peak = 0; peak < 3; peak++) {
    const height = CREST_LOW + Math.round(10 * fresh) + (2 - peak) * 3;
    const x = Math.round(wave.x - wave.direction * peak * 8);
    const time = wave.time + peak * 3;
    drawFan(painter, { x, y: wave.y, height, time, lean: wave.direction, water });
    drawFoot(painter, { x, y: wave.y, time, water });
  }

  painter.alpha(1);
}
