import { SHAPE } from '../sim/galaxy-history.js';

const FULL_WIDTH_RADIUS = 175;

export const widthOf = ({ R: radius }) => 0.6 + radius / FULL_WIDTH_RADIUS;

const brightnessOf = ({ light, order, blue }) =>
  light * (0.55 + 0.45 * order + 1.1 * blue * (1 - order));

function galaxyLook(galaxy, state, { spread, ownKey }) {
  return {
    ...galaxy,
    ...state,
    at: [galaxy.x * spread, galaxy.y * spread, galaxy.z * spread],
    own: galaxy.key === ownKey,
    light: brightnessOf(state),
    size: widthOf(galaxy) * state.size,
  };
}

function guestLook(look) {
  const { angle, away, size } = look.guest;
  const width = widthOf(look);
  const distance = away * width;
  const [x, y, depth] = look.at;
  const [tiltX, tiltY, tiltZ] = look.n;

  return {
    ...look,
    at: [x + Math.cos(angle) * distance, y + distance * 0.2, depth + Math.sin(angle) * distance],
    n: [tiltY, tiltZ, tiltX],
    seed: look.seed + 31,
    type: SHAPE.spiral,
    arms: 2,
    quasar: 0,
    size: width * size,
  };
}

export function galaxyLooks(galaxies, { stateOf, spread, ownKey, mostGuests }) {
  const looks = galaxies.map((galaxy) => galaxyLook(galaxy, stateOf(galaxy), { spread, ownKey }));
  const guests = looks.filter(({ guest }) => guest).slice(0, mostGuests);

  return [...looks, ...guests.map(guestLook)];
}
