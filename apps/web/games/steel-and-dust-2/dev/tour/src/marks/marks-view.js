import { missionAt } from '../../../../src/data/missions/index.js';
import { gameBox, sizeOverlay } from '../editor/screen-map.js';
import { rideShown } from '../timeline/ride-preview.js';
import { rideArt, rideTop } from '../timeline/ride-space.js';
import { drawMarks } from './draw-marks.js';
import { countByZone, inZone, rideOf, rideZoneId, zoneIdAt } from './mark-places.js';
import { renderMarks } from './marks-panel.js';

export const pickedMission = ({ controls }) => missionAt(Number(controls.mission.value));

const isRunning = ({ game, controls }) =>
  game.mode !== 'title' && game.missionIndex === Number(controls.mission.value);

export function zoneInView(context) {
  const { game } = context;
  if (!isRunning(context)) {
    return '0';
  }

  const ride = rideShown(game);

  return ride ? rideZoneId(ride.zone) : zoneIdAt(missionAt(game.missionIndex), game.player.x);
}

function nameOf(context, zoneId) {
  const ride = rideOf(zoneId);
  const { zones } = pickedMission(context);

  return ride === null ? zones[zoneId].label : `Ride to ${zones[ride + 1].label}`;
}

export function render(context) {
  const { marks, numbered, zone, picked, notChecked, scanned } = context;
  renderMarks(context.panel, {
    name: nameOf(context, zone),
    numbered: inZone(numbered, zone),
    done: marks.filter((mark) => mark.zone === zone && mark.state !== 'open'),
    total: numbered.length,
    isScanned: scanned.includes(zone),
    hasMarks: scanned.length > 0 || marks.length > 0,
    notChecked,
    picked,
    ...context.acts,
  });
  context.onCounts(countByZone(numbered));
}

export function follow(context) {
  if (context.going) {
    return;
  }

  const inView = zoneInView(context);
  if (inView !== context.inView) {
    Object.assign(context, { inView, zone: inView });
    render(context);
  }
}

export function cameraOf({ game, handle }) {
  if (!rideShown(game)) {
    return { x: game.camera.x, y: 0 };
  }

  const ride = game.stage.exit;
  const backdrop = handle.view()?.backdrops[missionAt(game.missionIndex).theme];

  return { x: 0, y: rideTop(ride, rideArt(backdrop, ride)) };
}

// a ride's marks have places on its own tall picture, so they and the road's never show together
function shownNow({ numbered, inView }) {
  return rideOf(inView) === null
    ? numbered.filter(({ mark }) => rideOf(mark.zone) === null)
    : inZone(numbered, inView);
}

export function draw(context) {
  const { panel, frame, colors, picked } = context;
  const { overlay } = panel;
  const scale = sizeOverlay(overlay);
  const paint = overlay.getContext('2d');
  paint.setTransform(scale, 0, 0, scale, 0, 0);
  paint.clearRect(0, 0, overlay.width, overlay.height);
  if (!context.isShown || !isRunning(context)) {
    return;
  }

  const box = gameBox(overlay, frame, frame.contentDocument.getElementById('game'));
  const numbered = shownNow(context);
  drawMarks(paint, { box, camera: cameraOf(context), numbered, picked, colors });
}
