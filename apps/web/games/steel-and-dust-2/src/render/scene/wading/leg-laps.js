import { BOAT_KINDS } from '../../../data/boats.js';
import { pictureFrame } from '../boat-frames.js';

// a picture of painted strokes, so many ways of laying them side by side, and how many rows of them are over the water's first
const WAYS = 3;
const OVER = 2;
const LAPS_TICKS = 16;
// a trunk's tip is thinner than a leg: only so much of the strokes' middle
const TIP = 14;
// and it ends lower: they begin a row further down, two ways of them one over the other, or its dark edge shows in their gaps
const TIP_OVER = 1;

// the strokes a pool laps round a leg with (`laps`), laid over the leg where it goes in, or it would end in one level
// line; each leg has its own, and they change as the water moves. `wide`: no more than so much of their middle
export function drawLaps(
  { context, pool, laps },
  { x, number, tick, wide = Infinity, over = OVER },
) {
  if (!laps?.width) {
    return;
  }

  const whole = laps.width / WAYS;
  const shown = Math.min(whole, wide);
  const way = (number + Math.floor(tick / LAPS_TICKS + number / 4)) % WAYS;
  const left = Math.round(x - shown / 2);
  if (left >= pool.left && left + shown <= pool.right) {
    context.drawImage(
      laps,
      ...[way * whole + (whole - shown) / 2, 0, shown, laps.height],
      ...[left, pool.row - over, shown, laps.height],
    );
  }
}

// where the tip of a trunk that hangs into the water is (`dabs` on its picture: its middle from the deck's left end, and how
// far it swings to either side in one round of the gait), and null while it is raised
function tipAt(boat, tick) {
  const { under = [], gait } = BOAT_KINDS[boat.kind];
  const trunk = under.find(({ dabs }) => dabs);
  const frame = trunk ? pictureFrame(trunk, { boat, gait, tick }) : gait.frames;
  if (frame >= gait.frames) {
    return null;
  }

  return boat.x + trunk.dabs.at + trunk.dabs.swings * Math.sin((frame / gait.frames) * 2 * Math.PI);
}

export function drawTipLaps(water, { boat, cameraX, tick }) {
  const x = tipAt(boat, tick);
  if (x !== null) {
    const number = BOAT_KINDS[boat.kind].gait.falls.length;
    for (const way of [number, number + 1]) {
      drawLaps(water, { x: x - cameraX, number: way, tick, wide: TIP, over: TIP_OVER });
    }
  }
}
