import { FX_COLORS } from '../../art/fx-colors.js';
import { hashInt } from '../../lib/math.js';

// how far the ring round him bows before and behind his middle: the water seen a little from over it
const BOW = 3;
// the ring lies this far out from his flanks
const OUT = 3;
// the ripples that run out from it, how far each goes and in how many ticks
const RIPPLES = 3;
const APART = 9;
const RUNS = 54;
// his picture in the water: how far it hangs under the ring, and how it sways
const HANGS = 6;
const SWAY = { period: 15, reach: 1.6 };
// the last of the water before the road's back edge
const LAST = 7;
const UNDER_WATER = 6;

const bowAt = (out, half) => Math.round(BOW * Math.sqrt(Math.max(0, 1 - (out / half) ** 2)));

// what of him the water leaves in sight: down to its ring round his waist, and past his flanks all
// that he reaches out over the road
export function cutByWater(context, { x, line, over, half }, { reach, tall }) {
  const middle = Math.round(x);
  const top = line - tall;
  for (const left of [middle - reach, middle + half]) {
    context.rect(left, top, reach - half, over - top);
  }

  for (let out = -half; out < half; out++) {
    context.rect(middle + out, top, 1, tall + bowAt(out, half));
  }
}

const isUnder = ({ surfacing, def }) => surfacing > def.surfaces.ticks - UNDER_WATER;

function drawArc(painter, { x, line }, { half, side, tall = 1, holds }) {
  const middle = Math.round(x);
  for (let out = -half; out <= half; out++) {
    if (holds(out)) {
      painter.rect(middle + out, line + side * bowAt(out, half), 1, tall);
    }
  }
}

const seedAt = (out, salt) => hashInt(((out + 200) >> 2) * 29 + salt * 131) % 16;

function drawRipples(painter, { stand, tick, side }) {
  for (let ring = 0; ring < RIPPLES; ring++) {
    const share = ((tick / RUNS + ring) % RIPPLES) / RIPPLES;
    const half = stand.half + OUT + Math.round(share * RIPPLES * APART);
    const turn = Math.floor((tick / RUNS + ring) / RIPPLES) * RIPPLES + ring;
    const [foam, thin] = FX_COLORS.wadeFoam;
    painter.use(share < 0.4 ? foam : thin);
    drawArc(painter, stand, {
      half,
      side,
      holds: (out) => seedAt(out, turn) < 10 - share * 8 && Math.abs(out) > stand.half * 0.3,
    });
  }
}

export function drawRingBehind(painter, { fighter, stand, tick }) {
  if (isUnder(fighter)) {
    return;
  }

  drawRipples(painter, { stand, tick, side: -1 });
  painter.use(FX_COLORS.wadeFoam[1]);
  drawArc(painter, stand, {
    half: stand.half + OUT,
    side: -1,
    holds: (out) => seedAt(out, tick >> 4) < 12,
  });
}

function drawPicture(painter, { stand, tick }) {
  const { x, line, half } = stand;
  for (let down = 1; down <= HANGS; down++) {
    const sway = Math.round(SWAY.reach * Math.sin(tick / SWAY.period + down));
    painter.use(FX_COLORS.wadeShade[down < 4 ? 0 : 1]);
    for (let out = -half; out < half; out += 4) {
      const seed = hashInt(out * 7 + down * 53) % 16;
      const row = line + bowAt(out, half) + down;
      if (seed < 15 - down * 1.6 && row < line + LAST) {
        painter.rect(Math.round(x) + out + sway, row, 3 + (seed & 1), 1);
      }
    }
  }
}

const TRAIL = 20;

function drawWake(painter, { fighter, stand }) {
  const { state, facing, walkDirection = 1 } = fighter;
  if (state !== 'walk') {
    return;
  }

  const back = -facing * walkDirection;
  const [foam, thin] = FX_COLORS.wadeFoam;
  for (let out = 0; out < TRAIL; out++) {
    const at = Math.round(stand.x) + back * (stand.half + OUT + out);
    if (hashInt(out * 17 + Math.floor(stand.x / 3)) % 16 < 13 - out / 2) {
      painter.use(out < 8 ? foam : thin).rect(at, stand.line + 1 + (out >> 3), 1, 1);
    }
  }
}

export function drawRingAhead(painter, { fighter, stand, tick }) {
  if (isUnder(fighter)) {
    return;
  }

  drawPicture(painter, { stand, tick });
  drawRipples(painter, { stand, tick, side: 1 });
  drawWake(painter, { fighter, stand });

  const [foam, thin] = FX_COLORS.wadeFoam;
  const half = stand.half + OUT;
  const beat = tick >> 3;
  painter.use(thin);
  drawArc(
    painter,
    { ...stand, line: stand.line + 1 },
    {
      half,
      side: 1,
      holds: (out) => seedAt(out, beat + 5) < 12,
    },
  );
  painter.use(foam);
  drawArc(painter, stand, { half, side: 1, holds: (out) => seedAt(out, beat) < 15 });
  drawArc(
    painter,
    { ...stand, line: stand.line - 1 },
    {
      half,
      side: 1,
      holds: (out) => seedAt(out, beat + 9) < 4,
    },
  );
}
