import { toOverlay } from '../editor/screen-map.js';
import { formPlace } from './form-place.js';

export function findNotePanel(doc) {
  const one = (name) => doc.querySelector(`[data-note="${name}"]`);
  const names = 'open status layer help box form words problem save cancel'.split(' ');

  return Object.fromEntries(names.map((name) => [name, one(name)]));
}

export function showNoteStatus(panel, text, tone = '') {
  panel.status.textContent = text;
  panel.status.dataset.tone = tone;
}

const inPixels = (sizes) =>
  Object.fromEntries(Object.entries(sizes).map(([side, size]) => [side, `${size}px`]));

function placeBox({ box, form, layer }, place) {
  Object.assign(box.style, inPixels(place));
  if (form.hidden) {
    return;
  }

  const formSize = { width: form.offsetWidth, height: form.offsetHeight };
  const layerSize = { width: layer.clientWidth, height: layer.clientHeight };
  const spot = formPlace({ box: place, form: formSize, layer: layerSize });
  Object.assign(form.style, inPixels(spot));
}

export function renderNote(panel, { phase, area, view, problem }) {
  const saving = phase === 'saving';
  const writing = phase === 'writing' || saving;
  panel.layer.hidden = phase === 'off';
  panel.open.setAttribute('aria-pressed', String(phase !== 'off'));
  panel.help.hidden = writing;
  panel.box.hidden = !area;
  panel.form.hidden = !writing;

  panel.problem.textContent = problem;
  panel.save.disabled = saving;
  panel.cancel.disabled = saving;
  panel.save.textContent = saving ? 'Saving…' : 'Save note';

  if (area) {
    placeBox(panel, toOverlay(view, 0, area));
  }
}
