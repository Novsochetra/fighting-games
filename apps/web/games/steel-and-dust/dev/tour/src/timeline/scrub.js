import { zoneIndexAt } from './road.js';

function roadX(timeline, event) {
  const box = timeline.track.getBoundingClientRect();
  const fraction = Math.min(Math.max((event.clientX - box.left) / box.width, 0), 1);

  return Math.round(fraction * timeline.mission.length);
}

function showHover(timeline, event) {
  const x = roadX(timeline, event);
  const zone = timeline.mission.zones[zoneIndexAt(timeline.mission, x)];

  timeline.hover.hidden = false;
  timeline.hover.style.left = `${(x / timeline.mission.length) * 100}%`;
  timeline.hover.firstElementChild.textContent = `${zone.label} · x ${x}`;
}

// a press on the timeline moves the hero there, and a drag keeps moving him, as a playhead
// dragged through a video shows each frame it passes
export function installScrub(timeline, onSeek) {
  let dragging = false;

  timeline.track.addEventListener('pointerdown', (event) => {
    if (!timeline.mission) {
      return;
    }

    dragging = true;
    timeline.track.setPointerCapture(event.pointerId);
    onSeek(roadX(timeline, event));
  });

  timeline.track.addEventListener('pointermove', (event) => {
    if (!timeline.mission) {
      return;
    }

    showHover(timeline, event);

    if (dragging) {
      onSeek(roadX(timeline, event));
    }
  });

  timeline.track.addEventListener('pointerup', () => (dragging = false));
  timeline.track.addEventListener('pointerleave', () => (timeline.hover.hidden = true));
}
