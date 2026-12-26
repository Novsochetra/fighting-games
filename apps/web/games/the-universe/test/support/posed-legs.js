import { HIP, KNEE, PARTS } from '../../src/view/suit/joints.js';
import { sculptSuit } from '../../src/view/suit/suit.js';

const THIGH = KNEE[1] - HIP[1];

// the pose runs on the graphics card, so a test works it out again here from these same lines
export const LEG_POSE = [
  'limb=-sin(phase)*wide*.72+fly*(.3+.12*aExt.y)',
  'joint=(max(0.,cos(phase))*1.15+.08)*wide+fly*.5',
];

function turned([y, depth], angle) {
  const [sine, cosine] = [Math.sin(angle), Math.cos(angle)];

  return [y * cosine - depth * sine, y * sine + depth * cosine];
}

function legPoints() {
  const { n, pos, piv, ext } = sculptSuit();

  return Array.from({ length: n }, (_, i) => ({
    at: pos.slice(i * 3, i * 3 + 3),
    pivot: piv.slice(i * 3, i * 3 + 3),
    part: ext[i * 4],
    side: ext[i * 4 + 1],
    bend: ext[i * 4 + 2],
  })).filter(({ part }) => part === PARTS.leg);
}

const points = legPoints();

export function posedLegs([step, wide, fly]) {
  return points.map(({ at, pivot, side, bend }) => {
    const phase = step + (side > 0 ? 0 : Math.PI);
    const limb = -Math.sin(phase) * wide * 0.72 + fly * (0.3 + 0.12 * side);
    const joint = (Math.max(0, Math.cos(phase)) * 1.15 + 0.08) * wide + fly * 0.5;

    const [y, depth] = turned([at[1] - pivot[1] - THIGH, at[2] - pivot[2]], joint * bend);
    const [height, behind] = turned([y + THIGH, depth], limb);

    return [at[0], height + pivot[1], behind + pivot[2]];
  });
}
