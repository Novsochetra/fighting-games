import { worldOf } from '../data/worlds.js';
import { DEGREE, TAU } from '../lib/scalar.js';

const LOWEST = 260;
const START_ASIDE = 0.9;

const placeOn = ({ x, z }, { angle, reach, height, aside = 0 }, terrain) => {
  const spotX = x + Math.sin(angle) * reach;
  const spotZ = z + Math.cos(angle) * reach;

  return {
    x: spotX,
    z: spotZ,
    y: Math.max(height, terrain.height(spotX, spotZ) + LOWEST),
    heading: (angle + Math.PI + aside) % TAU,
  };
};

// Everyone starts on one ring round the world's best view and flies along it, a little inward: face
// to face, the first pass would be over before anyone had steered.
export function startPlaces({ world, count, terrain }) {
  const { start } = worldOf(world);
  const facing = start.heading * DEGREE;
  const reach = 1500;
  const middle = {
    x: start.x + Math.sin(facing) * reach,
    z: start.z + Math.cos(facing) * reach,
  };

  return Array.from({ length: count }, (_, i) =>
    placeOn(
      middle,
      {
        angle: facing + Math.PI + (i / count) * TAU,
        reach,
        height: start.y + (i % 3) * 60,
        aside: START_ASIDE,
      },
      terrain,
    ),
  );
}

export function returnPlace({ seats, away, terrain, random }) {
  const others = seats.filter((seat) => seat !== away && seat.alive);
  const pivot = others.length ? others[Math.floor(random() * others.length)].jet : away.jet;
  const angle = random() * TAU;

  return placeOn(
    pivot,
    { angle, reach: 1500 + random() * 700, height: 420 + random() * 260 },
    terrain,
  );
}
