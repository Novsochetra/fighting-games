// the editor has no colours or type of its own: the game's page sets these from its own tokens
const NAMES = [
  'backdrop',
  'grid',
  'road',
  'ground',
  'point',
  'region',
  'object',
  'selected',
  'frame',
  'heat',
  'text',
  'font',
];

export function readPalette(element, getStyle) {
  const style = getStyle(element);

  return Object.fromEntries(
    NAMES.map((name) => [name, style.getPropertyValue(`--map-${name}`).trim()]),
  );
}
