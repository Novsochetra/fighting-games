import { refreshList } from './scene-list.js';

const asPressed = (button, isOn) => button.setAttribute('aria-pressed', String(Boolean(isOn)));

function refreshButtons({ parts, player, zoom, isBoxed, isSheet, isNoting, states, scene }) {
  const { on } = parts;
  on.play.textContent = player.clock.isOn ? 'Stop' : 'Play';
  on.speed.textContent = `Speed ${player.clock.speed}×`;
  on.zoom.textContent = `Zoom ${zoom}×`;
  asPressed(on.boxes, isBoxed);
  asPressed(on.sheet, isSheet);
  asPressed(on.note, isNoting);
  asPressed(on.good, states.of(scene.id) === 'good');
}

// the address names the scene and the frame, so it opens there again
function refreshAddress({ doc, scene, at }) {
  doc.defaultView.history.replaceState(null, '', `#${scene.id}/${at + 1}`);
}

export function refreshPage(lab) {
  const { parts, scene, frames, at, states } = lab;
  parts.title.textContent = scene.name;
  parts.status.textContent = lab.status;
  parts.slide.max = Math.max(0, frames.length - 1);
  parts.slide.value = at;
  parts.frame.textContent = frames.length ? `Frame ${at + 1} of ${frames.length}` : '';
  parts.sheet.hidden = !lab.isSheet;
  parts.form.hidden = !lab.isNoting;
  parts.key.hidden = !lab.isBoxed;
  refreshButtons(lab);
  if (!lab.player.clock.isOn) {
    refreshAddress(lab);
    refreshList(parts, { states, current: scene });
  }
}
