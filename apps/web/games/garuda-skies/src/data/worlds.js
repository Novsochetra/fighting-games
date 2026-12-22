import { directionTo } from '../lib/axes.js';
import { DEGREE } from '../lib/scalar.js';

// `sky` is where the sun is drawn; `light` is how high it stands for shadows, a little more than
// that where a true low sun would leave the whole land in the dark.
export const WORLDS = [
  {
    id: 'tropical',
    name: 'Tropical Paradise',
    note: 'Lagoons, reefs and jungle peaks',
    sun: { azimuth: 300, sky: 27, light: 36 },
    start: { x: 6400, y: 460, z: 5200, heading: 300 },
  },
  {
    id: 'frozen',
    name: 'Frozen Frontier',
    note: 'Fjords, glaciers and northern lights',
    sun: { azimuth: 208, sky: 11, light: 25 },
    start: { x: 5450, y: 190, z: 8000, heading: 331 },
  },
  {
    id: 'angkor',
    name: 'Angkor Kingdom',
    note: 'Five towers in the morning mist',
    sun: { azimuth: 104, sky: 7, light: 22 },
    start: { x: 5080, y: 140, z: 6042, heading: 94 },
  },
];

export const worldOf = (id) => WORLDS.find((world) => world.id === id) ?? WORLDS[0];

export function lightOf(id) {
  const { azimuth, light } = worldOf(id).sun;
  const [x, y, deep] = directionTo(azimuth * DEGREE, light * DEGREE);

  return { x, y, z: deep };
}

export function sunOf(id) {
  const { azimuth, sky } = worldOf(id).sun;

  return directionTo(azimuth * DEGREE, sky * DEGREE);
}
