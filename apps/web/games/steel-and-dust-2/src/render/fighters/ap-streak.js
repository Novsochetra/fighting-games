import { clamp } from '../../lib/math.js';
import { drawPainted } from '../fx/ghost-glow.js';

// the streak of light behind her in a swoop, painted once level and twice as it falls (bm_fx_ap_moves.py)
const STREAKS = [0, 25, 45].map((degrees) => ({
  name: degrees ? `ap-streak-${degrees}` : 'ap-streak',
  turn: (degrees * Math.PI) / 180,
}));
// its point lies inside her hair where that is thickest, so the ends of it lie on the light, and the
// middle of the picture so far behind that
const HEAD = { back: 10, up: 3 };
const HALF = 77;
// as steep as this it is whole, and as she levels off it goes out
const STEEP = 0.4;
const LEVEL = { slope: 0, across: 1, down: 0, steep: 0 };

// the way she comes down: how many pixels a pixel along, a step along it, and how steep that is, 0 to 1
export function fallOf(ai) {
  const falls = ai?.swoop?.falls ?? 0;
  if (falls <= 0) {
    return LEVEL;
  }

  const long = Math.hypot(1, falls);

  return { slope: falls, across: 1 / long, down: falls / long, steep: clamp(falls / STEEP, 0, 1) };
}

const nearest = (angle) =>
  STREAKS.reduce((best, one) =>
    Math.abs(one.turn - angle) < Math.abs(best.turn - angle) ? one : best,
  );

// which picture of it lies along her way down (`falls`: how many pixels a pixel along), where, and how strong.
// Half beaten her light is jade, and this with it
export function streakOf({ x, y, facing, falls, turned = 0 }) {
  const { name, turn } = nearest(Math.atan(falls));
  const back = HEAD.back + HALF;

  return {
    name: turned ? `${name}-turned` : name,
    x: x - facing * Math.cos(turn) * back,
    y: y - HEAD.up - Math.sin(turn) * back,
    alpha: clamp(falls / STEEP, 0, 1),
    flip: facing < 0,
  };
}

export function drawStreak(painter, fx, { x, y, facing, turned, ai }) {
  const falls = ai.swoop?.falls ?? 0;
  const { name, ...place } = streakOf({ x, y, facing, falls, turned });
  if (place.alpha > 0) {
    drawPainted(painter, fx, name, place);
  }
}
