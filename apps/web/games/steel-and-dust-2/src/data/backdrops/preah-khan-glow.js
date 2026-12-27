// the lights of Preah Khan, as sprites of its painted light: each helper gives a list to lay in `glow`.
// `x` is an offset from the zone's left wall, `floor` the row of the walk line it stands on

const SUN_WIDTH = 150;

// a list of lights as one effect of a zone's air; a ride leaves them where they stand. Light is added
// on, so over pale sand under an open sky it wants to be dimmed (`dim`, 0.4), and under a roof not
export const glow = (lights, { plane = 'front', dim = 1 } = {}) => ({
  ...{ kind: 'lightSprites', plane, ride: false, lit: true },
  lights: lights.flat().map((light) => ({ ...light, alpha: light.alpha * dim })),
});

// of a flame's light only this much falls on whoever passes before it: a warm rim, his own colours kept
const ON_FIGHTERS = 0.22;
const onTheFloor = ({ name }) => name.startsWith('pool-');

// the lights of flames, on the wall and the floor behind the fighters, and a little of them on the fighters
export const flames = (lights, { dim = 1 } = {}) => [
  glow(lights, { plane: 'wall', dim: dim * (1 - ON_FIGHTERS / 2) }),
  glow(
    lights.flat().filter((light) => !onTheFloor(light)),
    { dim: dim * ON_FIGHTERS },
  ),
];

const centred = (name, size, { x, y }) => ({ name, x, y: y - size / 2 });

// the light round the sun on the zone's plate: its middle as it stands on the screen at the zone's
// start, moving no more than the plate does
export const sunGlow = (x, y, { alpha = 0.5, parallax = 0.03 } = {}) => ({
  ...centred('halo-sun', SUN_WIDTH, { x, y }),
  ...{ alpha, parallax, flicker: 0.05 },
});

// light lying on a floor, from its walk line down
export const pool = (x, floor, { name = 'pool-amber', alpha = 0.6 } = {}) => ({
  ...{ name, x, y: floor - 2, alpha, flicker: 0.1 },
});

// candles, small and low; the wax lies in their light, so more than this and it is a white stick
export const candle = (x, floor, high = 6) => [
  { ...centred('halo-candle', 26, { x, y: floor - high }), alpha: 0.26, flicker: 0.22 },
  { ...centred('halo-amber', 48, { x, y: floor - high }), alpha: 0.32, flicker: 0.12 },
];

// a clay furnace's mouth `high` over the floor: its breath, the coals' light on the ground
export const furnace = (x, floor, high = 12) => [
  { ...centred('halo-furnace', 72, { x, y: floor - high }), alpha: 0.6, flicker: 0.22 },
  { ...pool(x, floor, { name: 'pool-ember' }), alpha: 0.7, flicker: 0.2 },
];

// sparks let go by a fire, each on its own way up: an effect, not a light
export const risingSparks = (emitters) => ({
  ...{ kind: 'embers', plane: 'front', drift: 1, tileWidth: 4000, ride: false },
  emitters: emitters.map(([x, y]) => ({ x, y })),
});
