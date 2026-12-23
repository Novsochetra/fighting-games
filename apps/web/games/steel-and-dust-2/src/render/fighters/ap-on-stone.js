import { AP_COLORS } from '../../art/ap-colors.js';
import { clamp } from '../../lib/math.js';
import { drawHush } from '../fx/ghost-glow.js';
import { drawGlow } from '../scene/lure-stamps.js';
import { drawLitCourt } from './ap-lit-court.js';
import { lookOf } from './ap-look.js';
import { OVER_COURT, drawVeil } from './ap-veil.js';

// one size, so it is made once: it grows and shrinks with her own light by how strong it is
const ON_STONE = {
  name: 'ap-on-stone',
  width: 208,
  height: 176,
  power: 1.1,
  ramp: [AP_COLORS.rim, AP_COLORS.deep, AP_COLORS.jade],
  blend: 'color-dodge',
};
// gone to gold, it falls on them as a lamp's does
const WARM_ON_STONE = {
  ...ON_STONE,
  name: 'ap-on-stone-warm',
  ramp: [AP_COLORS.warmRim, AP_COLORS.warm],
};
const STRONGEST_GLOW = 0.8;
const WARM_GLOW = 0.5;
const WHOLE = { wide: 46, tall: 46 };
// guttering, it still finds the stones right by her, or what is left of it would lie over them as a mist
const LEAST = 0.8;
// she brings a dusk with her, so her light shows before a pale sky too; it lies behind what that lights
const HUSH = { wide: 88, alpha: 0.5 };

// as pixel art fades
const inEighths = (share) => Math.round(8 * share) / 8;

const strengthOf = ({ wide, tall, alpha, warm }) =>
  inEighths(alpha * (1 - warm) * clamp((wide * tall) / (WHOLE.wide * WHOLE.tall), LEAST, 1));

function drawColdOnStone(painter, { x, y, left, sprites, strength }) {
  if (!drawLitCourt(painter, sprites, { x: x - left, y, left, alpha: strength })) {
    drawGlow(painter, { ...ON_STONE, x, y, alpha: STRONGEST_GLOW * strength });
  }
}

function drawOnStone(painter, { x, y, look, left, sprites }) {
  const strength = strengthOf(look);
  if (strength > 0) {
    drawColdOnStone(painter, { x, y, left, sprites, strength });
  }

  const alpha = WARM_GLOW * inEighths(look.warm * look.casts);
  drawGlow(painter, { ...WARM_ON_STONE, x, y, alpha });
}

// with the lamps out hers is the only light in the court: whatever stands near her is seen in it, stone by
// stone where the court has pictures of that, or brightened by its own tones; either way the dark
// between the stones stays dark
export function drawApOnStone(painter, { game, backdrop, mission }) {
  const sprites = backdrop?.zoneScenes?.fx;
  for (const fighter of game.fighters.filter(({ def }) => def?.floats)) {
    const { x, y } = fighter;
    const look = lookOf(fighter);
    if (look) {
      const left = mission?.zones[game.stage.zoneIndex].left ?? 0;
      drawHush(painter, { x, y, wide: HUSH.wide, alpha: HUSH.alpha * look.alpha * look.casts });
      drawVeil(painter, fighter, { look, fx: sprites, share: 1 - OVER_COURT });
      drawOnStone(painter, { x, y, look, left, sprites });
    }
  }
}
