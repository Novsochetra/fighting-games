import { removePath, setItemField, setItemProp } from '../edit/map-edits.js';
import { commit, mapOf } from '../edit/editor-state.js';
import { hasDepth } from '../draw/depth-strip.js';
import { button, element } from './dom.js';

function input(document, field, value, onChange) {
  if (field.type === 'select') {
    const options = field.options.map((option) =>
      element(document, 'option', { text: option, attrs: { value: option } }),
    );
    const select = element(document, 'select', {}, options);
    select.value = String(value ?? '');
    select.addEventListener('change', () => onChange(fromInput(field, select.value)));

    return select;
  }

  const multiline = field.type === 'lines';
  const node = element(document, multiline ? 'textarea' : 'input', {
    attrs: multiline ? { rows: 6 } : { type: field.type === 'number' ? 'number' : 'text' },
  });
  node.value = field.toText ? field.toText(value) : (value ?? '');
  node.addEventListener('change', () => onChange(fromInput(field, node.value)));

  return node;
}

function fromInput(field, text) {
  if (field.fromText) {
    return field.fromText(text);
  }

  return field.type === 'number' ? Number(text) : text;
}

function labelled(document, label, control) {
  return element(document, 'label', { className: 'map-field' }, [
    element(document, 'span', { text: label }),
    control,
  ]);
}

const SPOT_FIELD = { key: 'x', label: 'x', type: 'number', own: true };
const Y_FIELD = { key: 'y', label: 'y', type: 'number', own: true };
const WIDTH_FIELD = { key: 'width', label: 'Width', type: 'number', own: true };
const NOTE_FIELD = { key: 'note', label: 'Note', type: 'text', own: true };

function depthFields(kit, { ref, item }) {
  if (!hasDepth(kit, item) || kit.layers[ref.layer]?.type !== 'objects') {
    return [];
  }

  const options = Array.from({ length: kit.depth.lanes }, (_, lane) => String(lane));

  return [
    { key: 'depth', label: 'Depth lane', type: 'select', options, fromText: Number, own: true },
  ];
}

function itemFields(document, { store, kit, ref, item }) {
  const kind = kit.kinds?.[item.kind] ?? {};
  const placed = 'y' in item ? [SPOT_FIELD, Y_FIELD] : [SPOT_FIELD];
  const sized = 'width' in item ? [WIDTH_FIELD] : [];
  const fields = [
    ...placed,
    ...sized,
    ...depthFields(kit, { ref, item }),
    ...(kind.fields ?? []),
    NOTE_FIELD,
  ];
  const change = (field) => (value) =>
    store.update((state) => {
      const edit = field.own ? setItemField : setItemProp;

      return commit(state, edit(mapOf(state), ref, { key: field.key, value }));
    });
  const value = (field) => (field.own ? item[field.key] : item.props?.[field.key]);

  return [
    element(document, 'h2', { text: kind.name ?? item.kind }),
    ...fields.map((field) =>
      labelled(document, field.label, input(document, field, value(field), change(field))),
    ),
  ];
}

export function renderFields(document, { store, kit }) {
  const state = store.get();
  if (state.selection.length !== 1) {
    const text = state.selection.length ? `${state.selection.length} picked` : 'Nothing picked';

    return element(document, 'section', {}, [element(document, 'h2', { text })]);
  }

  const [ref] = state.selection;
  if (ref.path !== undefined) {
    const drop = () =>
      store.update((now) => ({ ...commit(now, removePath(mapOf(now), ref)), selection: [] }));

    return element(document, 'section', {}, [
      element(document, 'h2', { text: `Ground path ${ref.path + 1}` }),
      button(document, 'Remove path', drop),
    ]);
  }

  const map = mapOf(state);
  const item = map.layers.find((layer) => layer.id === ref.layer)?.items[ref.index];
  if (!item) {
    return element(document, 'section');
  }

  return element(document, 'section', {}, itemFields(document, { store, kit, ref, item }));
}
