import { itemsOf, layerOf } from '../../../../../packages/map/src/map-layers.js';

function tileProblems(map, tiles) {
  const ground = layerOf(map, 'ground');
  const strangers = new Set((ground?.data ?? []).filter((tile) => tile !== 0 && !tiles[tile]));

  return [...strangers].map((tile) => `ground has tile ${tile}, which the sandbox has no art for`);
}

function propProblems(map, lanes) {
  const props = itemsOf(map, 'props');
  const flags = props.filter((item) => item.kind === 'flag').length;
  const lost = props.filter(
    (item) =>
      'depth' in item && !(Number.isInteger(item.depth) && item.depth >= 0 && item.depth < lanes),
  );

  return [
    ...(flags === 1 ? [] : [`the map needs one flag to reach, not ${flags}`]),
    ...lost.map(
      (item) => `the ${item.kind} at x ${item.x} stands in no lane from 0 to ${lanes - 1}`,
    ),
  ];
}

export function mapRules({ tiles, lanes }) {
  return {
    id: 'map-sandbox',
    layers: {
      ground: { type: 'tiles' },
      props: { type: 'objects', kinds: ['coin', 'flag', 'bush', 'tree'] },
    },
    problems: (map) => [...tileProblems(map, tiles), ...propProblems(map, lanes)],
  };
}
