// @vitest-environment happy-dom
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { laneY } from '../../../../../packages/map-editor/src/draw/depth-strip.js';
import { toScreen } from '../../../../../packages/map-editor/src/draw/view.js';
import { mountEditor } from '../../../../../packages/map-editor/src/mount-editor.js';
import { MAP_KIT } from '../../../dev/map-editor/src/map-kit.js';
import { MAPS } from '../../../dev/map-editor/src/maps.js';

// happy-dom lays nothing out: the canvas is 1200x600 and draws into nothing
const CANVAS = { left: 0, top: 0, width: 1200, height: 600, right: 1200, bottom: 600 };

let root;

beforeEach(() => {
  const context = new Proxy({}, { get: () => () => {}, set: () => true });
  vi.spyOn(HTMLCanvasElement.prototype, 'getContext').mockReturnValue(context);
  vi.spyOn(HTMLCanvasElement.prototype, 'getBoundingClientRect').mockReturnValue(CANVAS);
  HTMLCanvasElement.prototype.setPointerCapture = () => {};
  vi.stubGlobal('requestAnimationFrame', (callback) => callback());
  root = document.createElement('div');
  document.body.append(root);
});

afterEach(() => {
  vi.restoreAllMocks();
  vi.unstubAllGlobals();
  delete HTMLCanvasElement.prototype.setPointerCapture;
  root.remove();
});

function mount() {
  return mountEditor(root, {
    window,
    kit: MAP_KIT,
    game: 'map-sandbox',
    maps: MAPS,
    storage: window.localStorage,
  });
}

const buttonNamed = (text) =>
  [...root.querySelectorAll('button')].find((node) => node.textContent === text);

function drag(store, from, to) {
  const canvas = root.querySelector('canvas');
  const at = (type, spot) => {
    const [clientX, clientY] = toScreen(store.get().view, spot);
    canvas.dispatchEvent(new PointerEvent(type, { clientX, clientY, pointerId: 1 }));
  };

  at('pointerdown', from);
  at('pointermove', to);
  at('pointerup', to);
}

const layerOf = (store, id) => store.get().history.present.layers.find((layer) => layer.id === id);

describe("the sandbox's map editor", () => {
  it('paints a box of stone into the sky, recorded as one step', () => {
    const { store } = mount();

    buttonNamed('Stone').click();
    buttonNamed('Box').click();
    drag(store, [40, 40], [70, 72]);

    const { data, columns } = layerOf(store, 'ground');
    const painted = [2, 3, 4].flatMap((row) => data.slice(row * columns + 2, row * columns + 5));
    expect(painted).toEqual(Array(9).fill(2));
    expect(store.get().history.past).toHaveLength(1);
  });

  it('lifts a coin both ways, and moves a bush to another depth lane', () => {
    const { store } = mount();
    const props = () => layerOf(store, 'props').items;
    const coin = props()[0];
    const bushIndex = props().findIndex((item) => item.kind === 'bush');
    const bush = props()[bushIndex];

    drag(store, [coin.x, coin.y], [coin.x + 16, coin.y - 24]);
    drag(store, [bush.x, laneY(MAP_KIT, bush.depth)], [bush.x, laneY(MAP_KIT, 2)]);

    expect(props()[0]).toMatchObject({ x: coin.x + 16, y: coin.y - 24 });
    expect(props()[bushIndex]).toMatchObject({ x: bush.x, depth: 2 });
  });

  it("edits a coin's y and a bush's lane from the panel, and offers no ground path", () => {
    const { store } = mount();
    const props = () => layerOf(store, 'props').items;
    const bushIndex = props().findIndex((item) => item.kind === 'bush');
    const fieldNamed = (label) =>
      [...root.querySelectorAll('.map-field')].find(
        (node) => node.querySelector('span').textContent === label,
      );
    const change = (label, value) => {
      const control = fieldNamed(label).querySelector('input, select');
      control.value = value;
      control.dispatchEvent(new Event('change'));
    };

    store.update((state) => ({ ...state, selection: [{ layer: 'props', index: 0 }] }));

    expect(fieldNamed('Depth lane')).toBeUndefined();

    change('y', '64');
    store.update((state) => ({ ...state, selection: [{ layer: 'props', index: bushIndex }] }));
    change('Depth lane', '2');

    expect(props()[0].y).toBe(64);
    expect(props()[bushIndex].depth).toBe(2);
    expect(buttonNamed('Ground path')).toBeUndefined();
  });
});
