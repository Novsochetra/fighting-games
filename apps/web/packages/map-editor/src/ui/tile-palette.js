import { EMPTY_TILE } from '../../../map/src/tile-grid.js';
import { tilesLayerId } from '../edit/tile-tools.js';
import { button, element } from './dom.js';

const PAINTS = [
  ['brush', 'Brush'],
  ['box', 'Box'],
  ['fill', 'Fill'],
];

function tilesOf(kit) {
  const painted = Object.entries(kit.tiles ?? {}).map(([id, tile]) => [Number(id), tile.name]);

  return [...painted, [EMPTY_TILE, 'Erase']];
}

function choose(store, kit, change) {
  const [firstTile] = tilesOf(kit)[0];

  return () =>
    store.update((state) => {
      const kept = state.tool?.paint ? state.tool : { paint: 'brush', tile: firstTile };

      return { ...state, tool: { ...kept, ...change }, selection: [] };
    });
}

function choices(document, { store, kit, entries, key }) {
  const tool = store.get().tool;

  return entries.map(([value, label]) => {
    const node = button(document, label, choose(store, kit, { [key]: value }));
    node.classList.toggle('is-picked', Boolean(tool?.paint) && tool[key] === value);

    return node;
  });
}

export function tileSection(document, { store, kit }) {
  return element(document, 'section', { className: 'map-tiles' }, [
    element(document, 'h2', { text: 'Tiles' }),
    ...choices(document, { store, kit, entries: tilesOf(kit), key: 'tile' }),
    ...choices(document, { store, kit, entries: PAINTS, key: 'paint' }),
  ]);
}

export const paintsTiles = (kit) => tilesLayerId(kit) !== null;
