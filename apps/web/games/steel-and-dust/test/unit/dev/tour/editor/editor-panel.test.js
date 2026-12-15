// @vitest-environment happy-dom
import { describe, expect, it } from 'vitest';

import { findPanel, renderPanel } from '../../../../../dev/tour/src/editor/editor-panel.js';

const PANEL = `
  <button data-edit="toggle"></button><button data-edit="undo"></button>
  <button data-edit="redo"></button><button data-edit="copy"></button>
  <button data-edit="remove"></button><button data-edit="save"></button>
  <button data-edit="discard"></button>
  <div data-edit-body></div><p data-edit-name></p><span data-edit-y-label></span>
  <div data-edit-fields><input data-edit-field="x" /><input data-edit-field="y" />
  <input data-edit-field="width" /><input type="checkbox" data-edit-field="behind" /></div>
  <p data-edit-note></p><div data-edit-actions></div>
  <p data-edit-count></p><ol data-edit-list></ol><p data-edit-status></p>
  <input type="checkbox" data-edit-outlines />`;

const steps = ['The Moat · jar: x 160 → 192', 'village scene · village-front: x none → 51'];

function shown(state) {
  document.body.innerHTML = PANEL;
  const panel = findPanel(document);
  renderPanel(panel, { editing: true, spec: null, ref: null, zoneLabels: [], undone: 0, ...state });

  return panel;
}

describe("the scene editor's panel", () => {
  it('counts the changes not saved, and says how many files they are in', () => {
    const panel = shown({ steps: steps.map((label) => ({ label })), docs: 2 });

    expect(panel.count.textContent).toBe('2 changes in 2 files not saved yet.');
    expect([...panel.list.children].map((item) => item.textContent)).toEqual(steps);
    expect(panel.save.disabled).toBe(false);
  });

  it('shows the layer picked, its fields as written, and no delete or copy for it', () => {
    const spec = { scenes: { village: { fronts: [{ name: 'village-front', offsetY: 46 }] } } };
    const ref = { doc: 'tonleSap', list: 'layers', at: ['scenes', 'village', 'fronts', 0] };
    const panel = shown({ steps: [], docs: 0, spec, ref });

    expect(panel.name.textContent).toBe('Painted layer: village scene · village-front');
    expect([panel.fields.x.value, panel.fields.y.value]).toEqual(['0', '46']);
    expect(panel.yLabel.textContent).toBe('Down');
    expect([panel.copy.disabled, panel.remove.disabled]).toEqual([true, true]);
    expect(panel.count.textContent).toBe('No changes yet.');
  });
});
