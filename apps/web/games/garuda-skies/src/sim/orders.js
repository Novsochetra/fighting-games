import { STEERING } from '../data/settings.js';
import { lengthOf } from '../lib/vectors.js';
import { offsetBetween } from '../lib/wrapped.js';
import { assistAim } from './assist.js';
import { lazyCommand, stickCommand, topCommand } from './commands.js';
import { seatOf } from './combat.js';
import { spotOf } from './jet.js';

const FLOOR = 230;
const HUNT_REACH = 2600;

const rivalOf = (match, { lock, gun }) => seatOf(match, gun.target ?? lock.target);

// Seen from above a player cannot judge height, so the jet goes to the height of its nearest rival.
function heightFor(match, you) {
  const rivals = match.seats
    .filter((seat) => seat !== you && seat.alive)
    .map((seat) => ({
      height: seat.jet.y,
      gap: lengthOf(offsetBetween(spotOf(you.jet), spotOf(seat.jet))),
    }))
    .filter(({ gap }) => gap < HUNT_REACH)
    .sort((first, second) => first.gap - second.gap);

  return Math.max(you.jet.ground + FLOOR, rivals[0]?.height ?? 420);
}

export function orderFrom(controls, { match, you, view, aim, settings, home }) {
  if (!controls.isSteered) {
    return { ...lazyCommand(you.jet, { time: match.time, ...home }), burner: controls.burner };
  }

  if (view === 'top') {
    return topCommand(you.jet, aim, { burner: controls.burner, height: heightFor(match, you) });
  }

  const feel = STEERING[settings.steering];
  const upward = settings.invert ? -controls.y : controls.y;
  const stick = { x: controls.x * feel, y: upward * feel };
  const push = Math.min(1, Math.hypot(controls.x, controls.y));

  return assistAim(stickCommand(stick, controls.burner), you, rivalOf(match, you), push);
}
