import { VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { loadBackdropImage, loadCliff } from './backdrop-image.js';
import { sceneSpan } from './zone-scenes.js';

// how far a zone's ground reaches past the edge of its stretch, and the rows between the edge's
// turns
const RAGGED = 11;
const RAGGED_STEP = 3;

// a zone can pave its stretch of road with a strip of its own (`zoneGrounds`, by scene name), its
// surface row `top` as the road's own strip has, and give its steps a face cut from that strip
export function loadZoneGrounds(loaders, folder, grounds = {}) {
  return Object.fromEntries(
    Object.entries(grounds).map(([scene, { name, top, cliff }]) => [
      scene,
      Object.assign(loadBackdropImage(loaders, `${folder}/${name}.png`), {
        top,
        cliff: cliff ? loadCliff(loaders, folder, cliff) : null,
      }),
    ]),
  );
}

// a zone's own ground runs from the middle of the road before it to the middle of the road after,
// as its scenes do; only the stretches in view and loaded are drawn
export function zoneGroundStretches(mission, zoneGrounds, cameraX) {
  return mission.zones.flatMap((zone, index) => {
    const texture = zoneGrounds?.[zone.scene];
    const { from, to } = sceneSpan(mission, index);
    const inView = to + RAGGED > cameraX && from - RAGGED < cameraX + VIEW_WIDTH;

    return texture?.ready && inView ? [{ from, to, texture }] : [];
  });
}

// two grounds meet on a ragged edge, as rock meets earth, never on a straight line
export function raggedX(x, y) {
  return x + Math.round(7 * Math.sin(y / 4.1) + 4 * Math.sin(y / 1.7 + 1));
}

function traceStretch(context, { from, to }) {
  context.moveTo(raggedX(from, 0), 0);
  for (let y = RAGGED_STEP; y <= VIEW_HEIGHT; y += RAGGED_STEP) {
    context.lineTo(raggedX(from, y), y);
  }

  for (let y = VIEW_HEIGHT; y >= 0; y -= RAGGED_STEP) {
    context.lineTo(raggedX(to, y), y);
  }

  context.closePath();
}

// the road's own ground is drawn everywhere but a zone's stretch, and the zone's only there; a
// tiled zone's stretch (`cutouts`) ends on a straight edge, as its blocks do
export function clipOutside(context, stretches, { cameraX, cutouts = [] }) {
  context.beginPath();
  context.rect(cameraX - RAGGED, 0, VIEW_WIDTH + RAGGED * 2, VIEW_HEIGHT);
  stretches.forEach((stretch) => traceStretch(context, stretch));
  cutouts.forEach(({ from, to }) => context.rect(from, 0, to - from, VIEW_HEIGHT));
  context.clip('evenodd');
}

export function clipInside(context, stretch) {
  context.beginPath();
  traceStretch(context, stretch);
  context.clip();
}
