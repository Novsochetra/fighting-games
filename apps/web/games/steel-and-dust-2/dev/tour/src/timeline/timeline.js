import { rideName, rideStretches } from './road.js';

// zone blocks take turns at these tones, so two zones side by side never look alike
const TONES = 4;
const FOLLOW_MARGIN = 0.15;

export function findTimeline(doc) {
  const pick = (name) => doc.querySelector(`[data-timeline-${name}]`);
  const names = ['where', 'zoom', 'scroll', 'track', 'zones', 'film', 'playhead', 'hover'];

  return { ...Object.fromEntries(names.map((name) => [name, pick(name)])), mission: null };
}

function span(timeline, className, from, to) {
  const item = timeline.track.ownerDocument.createElement('div');
  item.className = className;
  item.style.left = `${(from / timeline.mission.length) * 100}%`;
  item.style.width = `${((to - from) / timeline.mission.length) * 100}%`;

  return item;
}

function zoneBlock(timeline, zone, i) {
  const block = span(timeline, 'timeline-zone', zone.left, zone.right);
  block.dataset.tone = String(i % TONES);
  block.textContent = `${i + 1} ${zone.label}`;
  block.title = zone.label;

  return block;
}

function rideBlock(timeline, { from, to, zone }) {
  const { zones } = timeline.mission;
  const block = span(timeline, 'timeline-zone timeline-ride-name', from, to);
  block.textContent = rideName(zones[zone].exit);
  block.title = `${block.textContent} to ${zones[zone + 1].label}`;

  return block;
}

// a ride's stripes lie under the strip, which covers them with its pictures as the ride plays
export function layOut(timeline, mission, strip) {
  timeline.mission = mission;

  const zones = mission.zones.map((zone, i) => zoneBlock(timeline, zone, i));
  const stretches = rideStretches(mission);
  const rides = stretches.map((stretch) => rideBlock(timeline, stretch));
  const stripes = stretches.map(({ from, to }) => span(timeline, 'timeline-ride', from, to));

  timeline.zones.replaceChildren(...zones, ...rides);
  timeline.film.replaceChildren(...stripes, strip);
}

export function markStuck(timeline, spots) {
  timeline.film.querySelectorAll('.timeline-stuck').forEach((mark) => mark.remove());

  for (const spot of spots) {
    const mark = span(timeline, 'timeline-stuck', spot.x, spot.x);
    mark.style.width = '';
    mark.title = `The autopilot got stuck here (${spot.zone}, x ${spot.x})`;
    timeline.film.append(mark);
  }
}

function follow(timeline, fraction) {
  const { scroll } = timeline;
  const at = fraction * scroll.scrollWidth;
  const margin = scroll.clientWidth * FOLLOW_MARGIN;
  if (at < scroll.scrollLeft + margin || at > scroll.scrollLeft + scroll.clientWidth - margin) {
    scroll.scrollLeft = at - scroll.clientWidth / 2;
  }
}

export function movePlayhead(timeline, x, where) {
  if (!timeline.mission) {
    return;
  }

  const fraction = x / timeline.mission.length;
  timeline.playhead.style.left = `${fraction * 100}%`;
  timeline.where.textContent = where;
  follow(timeline, fraction);
}

export function setZoom(timeline, zoom) {
  timeline.track.style.width = `${zoom * 100}%`;
}
