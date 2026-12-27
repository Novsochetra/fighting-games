import { COLORS } from '../../art/colors.js';
import { FX_COLORS } from '../../art/fx-colors.js';
import { hitboxOf, swingBox } from '../../sim/combat/boxes.js';
import { rootLineReach } from '../../sim/hazards/fig-roots.js';
import { spikeLineReach } from '../../sim/hazards/spikes.js';
import { snap } from '../fx/fine-pixels.js';
import { drawText } from '../text/draw-text.js';
import { drawWindMark } from './wind-mark.js';

// a lane runs as far as the rush or wave goes; a tail sweep's as far as the tail reaches, and a
// spike line's as far as its spikes rise, both growing with the boss
function laneLength(fighter) {
  const move = fighter.move;
  if (move.lane === 'reach') {
    const [ahead, , width] = hitboxOf(fighter, move);
    const reach = (ahead + width) * fighter.scale;

    return move.sheltered ? Math.min(reach, fighter.laneEnd ?? reach) : reach;
  }

  if (move.lane === 'spikes') {
    return spikeLineReach(fighter, move.spikes);
  }

  if (move.lane === 'roots') {
    return rootLineReach(fighter, move.roots);
  }

  return move.lane ?? 130;
}

// a lane grown with the boss is cut to whole screen pixels, so its far end never falls between two
function chargeLane(painter, fighter, { floor, direction }) {
  const length = snap(laneLength(fighter));
  const x = direction > 0 ? fighter.x : fighter.x - length;
  painter.use(COLORS.red).rect(x, floor - 1, length, 6);
  for (let i = 1; i < Math.round(length / 22); i++) {
    drawText(painter, direction > 0 ? '>' : '<', {
      x: fighter.x + direction * i * 22,
      y: floor - 9,
      color: COLORS.coral,
      align: 'center',
      shadow: null,
    });
  }
}

function slamZone(painter, fighter, floor) {
  const move = fighter.move;
  const box = swingBox(fighter);
  const extra = move.id === 'slam' ? 40 : 0;
  const width = snap(box.width + extra * 2);
  painter.use(COLORS.red).rect(box.x - extra, floor - 1, width, 6);
  painter.use(FX_COLORS.dangerLight).rect(box.x - extra, floor - 1, width, 1);
}

function windZone(painter, fighter, { floor, progress }) {
  const { x, width } = swingBox(fighter);
  const { facing, moveTime: time } = fighter;
  drawWindMark(painter, { from: Math.round(x), width, floor, progress, time, facing });
}

// a leap or a drop marks its spot itself, and a pass its whole way with his shadow (krut-shadow.js)
const isMarkedOtherwise = (move) =>
  Boolean(move.leapAt || move.skyDive || move.pass || move.landsHardAt === 0);

// boss wind-ups mark the ground they are about to hit, on the floor the boss stands on; a rush or
// a wave marks the lane it runs down, and a leap or a drop from above only the spot it lands on
// (pounce-mark.js)
export function drawDangerZone(painter, fighter, tickCount, floor) {
  const move = fighter.move;
  const progress = 1 - (move.startup - fighter.moveTime) / move.startup;
  painter.alpha(0.3 + 0.4 * progress * ((tickCount >> 2) & 1 ? 1 : 0.55));
  if (move.id === 'charge' || move.lane) {
    chargeLane(painter, fighter, { floor, direction: fighter.facing });
    if (move.laneBothWays) {
      chargeLane(painter, fighter, { floor, direction: -fighter.facing });
    }
  } else if (move.marks === 'wind') {
    windZone(painter, fighter, { floor, progress });
  } else if (move.hitbox && !isMarkedOtherwise(move)) {
    slamZone(painter, fighter, floor);
  }

  painter.alpha(1);
}
