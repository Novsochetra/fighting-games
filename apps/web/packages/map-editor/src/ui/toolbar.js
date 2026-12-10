import { isDirty, openMap, redone, undone } from '../edit/editor-state.js';
import { button, element } from './dom.js';
import { markButtons } from './marks.js';

const GRIDS = [1, 4, 8, 16, 32];

function mapPicker(document, store) {
  const state = store.get();
  const options = state.maps.map((entry, i) => {
    const edited = i !== state.current && entry.map !== state.saved[i];

    return element(document, 'option', {
      text: `${entry.map.name}${edited ? ' •' : ''}`,
      attrs: { value: i },
    });
  });
  const select = element(document, 'select', { attrs: { 'aria-label': 'Map' } }, options);
  select.value = String(state.current);
  select.addEventListener('change', () =>
    store.update((now) => openMap(now, Number(select.value))),
  );

  return select;
}

function gridPicker(document, store) {
  const options = GRIDS.map((grid) =>
    element(document, 'option', { text: `Snap ${grid}`, attrs: { value: grid } }),
  );
  const select = element(document, 'select', { attrs: { 'aria-label': 'Snap' } }, options);
  select.value = String(store.get().grid);
  select.addEventListener('change', () =>
    store.update((state) => ({ ...state, grid: Number(select.value) })),
  );

  return select;
}

function toggle(document, store, { label, key }) {
  const node = button(document, label, () => store.update((now) => ({ ...now, [key]: !now[key] })));
  node.classList.toggle('is-picked', Boolean(store.get()[key]));

  return node;
}

export function renderToolbar(document, { store, kit, actions }) {
  const state = store.get();
  const frame = toggle(document, store, { label: 'Screen frame (F)', key: 'frame' });
  const art = kit.art ? [toggle(document, store, { label: 'Art (A)', key: 'art' })] : [];

  return element(document, 'div', { className: 'map-toolbar' }, [
    mapPicker(document, store),
    button(document, 'Undo', () => store.update(undone)),
    button(document, 'Redo', () => store.update(redone)),
    gridPicker(document, store),
    frame,
    ...art,
    ...markButtons(document, { store, kit, actions }),
    button(document, 'Play from here (P)', actions.play),
    button(document, isDirty(state) ? 'Save •' : 'Save', actions.save),
    element(document, 'output', { text: state.status }),
  ]);
}
