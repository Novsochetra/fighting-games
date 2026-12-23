const ROAD = 184;
// how far each of the kit's loose pieces hangs down over the edge it is laid on
const HANGS = {
  'lip-0': 12,
  'lip-1': 11,
  'lip-2': 12,
  'fern-0': 8,
  'fern-1': 11,
  'fern-2': 8,
  'fern-3': 8,
  root: 22,
};

export const kit = (name, x, down = 0) => [x, `field-kit-${name}`, -HANGS[name] - down];

// a picture that stands behind the road with its foot on a row of the screen, not on the ground before it,
// whose rise at its middle is `rise`
export const behindAt = (name, middle, foot, rise) => [middle, name, 'behind', ROAD - rise - foot];

export const onDeck = (name, x) => [x, name, 'top'];

// creepers out of the leaves over the screen, [x, how long]: they sway
export const hung = (name, ...places) => places.map(([x, long]) => [x, `${name}-${long}`, 'sky']);
