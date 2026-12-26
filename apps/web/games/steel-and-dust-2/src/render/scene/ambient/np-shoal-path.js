import { smoothstep } from '../../../lib/math.js';
import { wrapX } from './motion.js';
import { lerp } from './np-motion.js';

// the way of one fish of a shoal: over to the far column in a bow, round, and back in a bow under the first
// one. All of a shoal swim the same line, each `late` by so many ticks and a little `aside` of it
export function shoal({ x: [from, to], y, ticks, rest, bend, late = 0, aside = 0 }, time) {
  const leg = ticks + rest;
  const local = wrapX(time - late, leg * 2);
  const isBack = local >= leg;
  const swum = Math.min(1, (local % leg) / ticks);
  const turned = Math.max(0, (local % leg) - ticks) / rest;
  const share = smoothstep(swum);
  const ahead = to > from === isBack ? -1 : 1;

  return {
    x: isBack ? lerp(to, from, share) : lerp(from, to, share),
    y: y + aside + (isBack ? 1 : -1) * bend * Math.sin(Math.PI * share),
    direction: turned > 0.5 ? -ahead : ahead,
    pose: turned > 0 ? 'turning' : undefined,
  };
}
