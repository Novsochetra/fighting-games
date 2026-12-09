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
  'edge',
  'text',
  'font',
];

const read = (style, name) => style.getPropertyValue(`--map-${name}`).trim();

export function readPalette(element, getStyle, kit) {
  const style = getStyle(element);
  const colors = Object.values(kit.tiles ?? {}).map((tile) => tile.color);

  return {
    ...Object.fromEntries(NAMES.map((name) => [name, read(style, name)])),
    tiles: Object.fromEntries(colors.map((color) => [color, read(style, `tile-${color}`)])),
  };
}
