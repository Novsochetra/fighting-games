import { pointIn, toWorld } from '../editor/screen-map.js';
import { areaBetween } from './note-area.js';
import { show, viewOf } from './note-state.js';

const inView = (notes, event) => toWorld(viewOf(notes), 0, pointIn(notes.panel.layer, event));

export function wireDrawing(notes) {
  const { layer, form, words } = notes.panel;
  layer.addEventListener('pointerdown', (event) => {
    if (event.button !== 0 || notes.phase === 'saving' || form.contains(event.target)) {
      return;
    }

    event.preventDefault();
    layer.setPointerCapture(event.pointerId);
    const from = inView(notes, event);
    show(notes, { phase: 'drawing', from, area: areaBetween(from, from), problem: '' });
  });

  layer.addEventListener('pointermove', (event) => {
    if (notes.from) {
      show(notes, { area: areaBetween(notes.from, inView(notes, event)) });
    }
  });

  layer.addEventListener('pointerup', () => {
    if (notes.from) {
      show(notes, { phase: 'writing', from: null });
      words.focus();
    }
  });

  layer.addEventListener('pointercancel', () => {
    if (notes.from) {
      show(notes, { from: null, area: null });
    }
  });
}
