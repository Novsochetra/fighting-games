import { VIEW_HEIGHT, VIEW_WIDTH } from '../../../src/config.js';
import { stopsAlong } from './camera-stops.js';

const KINDS = ['full', 'plain', 'ground'];

// a zone with the road that is walked from it to the next one, so no part of the road is left out
export function scanZones(mission) {
  const { zones } = mission;

  return zones.map((zone, index) => {
    const next = zones[index + 1];
    const isWalkedOn = next && !zone.exit;

    return {
      id: String(index),
      name: zone.label,
      left: index === 0 ? 0 : zone.left,
      right: isWalkedOn ? next.left : zone.right,
      top: 0,
      bottom: VIEW_HEIGHT,
    };
  });
}

const roadShots = ({ id, left, right }) =>
  stopsAlong({ from: left, to: right, screen: VIEW_WIDTH }).flatMap((x) =>
    KINDS.map((kind) => ({ zone: id, kind, x, y: 0, width: VIEW_WIDTH, height: VIEW_HEIGHT })),
  );

export function planShots(mission, { zone: asked = null, rides = [] } = {}) {
  const zones = [...scanZones(mission), ...rides.map((ride) => ride.zone)];
  const shots = [...scanZones(mission).flatMap(roadShots), ...rides.flatMap((ride) => ride.shots)];
  const picked = asked === null ? shots : shots.filter(({ zone }) => zone === String(asked));
  if (!picked.length) {
    const ids = zones.map(({ id }) => id).join(', ');
    throw new Error(`There is no zone ${asked} in ${mission.name}. Its zones: ${ids}.`);
  }

  return { zones, shots: picked };
}
