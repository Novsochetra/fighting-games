// @vitest-environment happy-dom
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { installKeys } from '../../../../../packages/map-editor/src/ui/keys.js';
import { installMarks } from '../../../../../packages/map-editor/src/ui/marks.js';
import { mountEditor } from '../../../../../packages/map-editor/src/mount-editor.js';
import { MAP_KIT } from '../../../dev/map-editor/src/map-kit.js';
import { MAPS } from '../../../dev/map-editor/src/maps.js';
import { testPlayPorts } from '../../../src/boot/map-start.js';

// happy-dom draws nothing and lays nothing out: the canvas is 1200x600 and records what is drawn
const CANVAS = { left: 0, top: 0, width: 1200, height: 600, right: 1200, bottom: 600 };

function recordingContext() {
  const calls = [];
  const record =
    (name) =>
    (...args) =>
      calls.push([name, ...args]);

  return {
    calls,
    context: new Proxy(
      {},
      { get: (target, name) => target[name] ?? record(name), set: () => true },
    ),
  };
}

let root;
let drawn;
let opened;
let keys;
let pageEvents;

function mount(kit = MAP_KIT) {
  const editor = mountEditor(root, {
    window,
    kit,
    game: 'steel-and-dust',
    maps: MAPS,
    storage: window.localStorage,
  });
  installKeys(keys, editor);
  installMarks(pageEvents, editor);

  return editor;
}

const press = (canvas, type, [x, y], extra = {}) =>
  canvas.dispatchEvent(
    new PointerEvent(type, { clientX: x, clientY: y, pointerId: 1, bubbles: true, ...extra }),
  );

beforeEach(() => {
  drawn = recordingContext();
  opened = vi.fn();
  vi.spyOn(HTMLCanvasElement.prototype, 'getContext').mockReturnValue(drawn.context);
  vi.spyOn(HTMLCanvasElement.prototype, 'getBoundingClientRect').mockReturnValue(CANVAS);
  HTMLCanvasElement.prototype.setPointerCapture = () => {};
  vi.stubGlobal('requestAnimationFrame', (callback) => callback());
  vi.stubGlobal('open', opened);
  keys = new EventTarget();
  pageEvents = new EventTarget();
  window.localStorage.clear();
  root = document.createElement('div');
  document.body.append(root);
});

afterEach(() => {
  vi.restoreAllMocks();
  vi.unstubAllGlobals();
  delete HTMLCanvasElement.prototype.setPointerCapture;
  root.remove();
});

const key = (init) => keys.dispatchEvent(new KeyboardEvent('keydown', init));
const pick = (store, ref) => store.update((state) => ({ ...state, selection: [ref] }));
const layerOf = (store, id) => store.get().history.present.layers.find((layer) => layer.id === id);

function changeField(label, value) {
  const field = [...root.querySelectorAll('.map-field')].find(
    (node) => node.querySelector('span').textContent === label,
  );
  const input = field.querySelector('input, textarea, select');
  input.value = value;
  input.dispatchEvent(new Event('change'));
}

describe("Steel & Dust's map editor", () => {
  it('opens on the first mission, drawing its zones and ground, with no problems', () => {
    mount();

    expect(root.querySelector('select[aria-label="Map"]').value).toBe('0');
    expect(drawn.calls.some(([name]) => name === 'fillRect')).toBe(true);
    expect(root.textContent).toContain('No problems');
    expect(
      [...root.querySelectorAll('.map-palette button')].map((node) => node.textContent),
    ).toContain('Platform');
  });

  it("draws the game's art under the map, and turns it off and on with A", () => {
    const art = { draw: vi.fn(), watch: vi.fn() };
    const { store } = mount({ ...MAP_KIT, art });
    const artButton = () =>
      [...root.querySelectorAll('.map-toolbar button')].find(
        (node) => node.textContent === 'Art (A)',
      );

    expect(art.watch).toHaveBeenCalledOnce();
    expect(art.draw.mock.calls[0][1]).toMatchObject({ map: MAPS[0].map, index: 0 });
    expect(artButton().classList.contains('is-picked')).toBe(true);

    art.draw.mockClear();
    key({ key: 'a' });

    expect(store.get().art).toBe(false);
    expect(artButton().classList.contains('is-picked')).toBe(false);
    expect(art.draw).not.toHaveBeenCalled();
  });

  it('shows no art button for a kit with no art', () => {
    mount();

    expect(root.querySelector('.map-toolbar').textContent).not.toContain('Art (A)');
  });

  it('places a platform from the palette, shows its fields, and undoes it', () => {
    const { store } = mount();
    const before = store.get().history.present.layers[3].items.length;

    [...root.querySelectorAll('.map-palette button')]
      .find((node) => node.textContent === 'Platform')
      .click();
    press(root.querySelector('canvas'), 'pointerdown', [600, 300]);
    press(root.querySelector('canvas'), 'pointerup', [600, 300]);

    expect(store.get().history.present.layers[3].items).toHaveLength(before + 1);
    key({ key: 'z', ctrlKey: true });
    expect(store.get().history.present.layers[3].items).toHaveLength(before);
  });

  it('opens another mission, and plays the game from the middle of the view', () => {
    const { store } = mount();
    const picker = root.querySelector('select[aria-label="Map"]');
    picker.value = '4';
    picker.dispatchEvent(new Event('change'));
    key({ key: 'p' });

    expect(store.get().history.present.name).toBe(MAPS[4].map.name);
    expect(opened).toHaveBeenCalledWith(
      expect.stringMatching(/^\.\.\/\.\.\/index\.html\?map-start=4:\d+$/),
      'map-editor-play',
    );
  });

  it("edits a platform's width and a zone's waves through their fields", () => {
    const { store } = mount();
    const platform = layerOf(store, 'props').items.findIndex((item) => item.kind === 'platform');

    pick(store, { layer: 'props', index: platform });
    changeField('Width', '96');
    pick(store, { layer: 'zones', index: 0 });
    changeField('Waves', 'grunt\ndrop: knife, knife');

    expect(layerOf(store, 'props').items[platform].props.width).toBe(96);
    expect(layerOf(store, 'zones').items[0].props.waves).toEqual([
      { kinds: ['grunt'] },
      { kinds: ['knife', 'knife'], ambush: 'drop' },
    ]);
  });

  it('removes what is picked with Delete, and lets go of it with Escape', () => {
    const { store } = mount();
    const count = layerOf(store, 'props').items.length;

    pick(store, { layer: 'props', index: 0 });
    key({ key: 'Escape' });
    expect(store.get().selection).toEqual([]);

    pick(store, { layer: 'props', index: 0 });
    key({ key: 'Delete' });
    expect(layerOf(store, 'props').items).toHaveLength(count - 1);
  });

  it('saves with Ctrl+S to the dev server, or shows why it could not', async () => {
    const fetch = vi.fn(() =>
      Promise.resolve({ ok: true, status: 200, json: () => Promise.resolve({ saved: true }) }),
    );
    vi.stubGlobal('fetch', fetch);
    const { store } = mount();
    pick(store, { layer: 'props', index: 0 });
    key({ key: 'Delete' });

    key({ key: 's', ctrlKey: true });
    await vi.waitFor(() => expect(root.textContent).toContain('Saved 01-pine-ridge.js.'));
    expect(JSON.parse(fetch.mock.calls[0][1].body)).toMatchObject({ file: '01-pine-ridge.js' });
    expect(root.querySelector('.map-toolbar').textContent).not.toContain('Save •');

    fetch.mockResolvedValueOnce({
      ok: false,
      status: 422,
      json: () => Promise.resolve({ error: 'name is missing' }),
    });
    key({ key: 's', ctrlKey: true });
    await vi.waitFor(() => expect(root.textContent).toContain('name is missing'));
  });

  it('adds a ground path, saves a pick as a prefab and stamps it further on', () => {
    const { store } = mount();
    const buttonNamed = (text) =>
      [...root.querySelectorAll('button')].find((node) => node.textContent === text);
    const paths = layerOf(store, 'ground').paths.length;

    buttonNamed('Ground path').click();
    pick(store, { layer: 'ground', path: paths, point: 0 });
    const name = root.querySelector('.map-prefabs input');
    name.value = 'Hump';
    buttonNamed('Save picked as prefab').click();
    buttonNamed('Hump').click();
    press(root.querySelector('canvas'), 'pointerdown', [900, 300]);

    const [added, stamped] = layerOf(store, 'ground').paths.slice(paths);
    expect(stamped.points.length).toBe(added.points.length);
    expect(stamped.points[0]).toBeGreaterThan(added.points[0]);
  });

  it("shows where heroes died in the game's test plays, and clears them", () => {
    mount();

    testPlayPorts(window.localStorage).markDeath({ map: 0, x: 640, y: 190 });
    testPlayPorts(window.localStorage).markDeath({ map: 3, x: 900, y: 190 });
    pageEvents.dispatchEvent(new Event('storage'));
    key({ key: 'h' });

    const buttonNamed = (text) =>
      [...root.querySelectorAll('button')].find((node) => node.textContent === text);
    expect(buttonNamed('Deaths 1 (H)').classList.contains('is-picked')).toBe(true);
    expect(drawn.calls).toContainEqual(['arc', 640, 190, 14, 0, Math.PI * 2]);

    buttonNamed('Clear deaths').click();

    expect(buttonNamed('Deaths 0 (H)')).toBeDefined();
    expect(buttonNamed('Clear deaths')).toBeUndefined();
  });
});
