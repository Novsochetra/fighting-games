import { RENDER_SCALE, VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { riderDrift } from '../../sim/stage/ride-motion.js';
import { drawCounterweight } from './counterweight.js';
import { rideColors } from './ride-colors.js';
import { drawDroppedFloor } from './broken-floor.js';
import { drawRideLife } from './ride-life.js';
import { drawLurkers } from './ride-lurkers.js';
import { drawRiders } from './ride-riders.js';
import { drawOpenSky } from './open-sky.js';
import { drawJoins } from './ride-joins.js';
import { drawShaft } from './shaft.js';
import { drawPlates } from './shaft-plates.js';
import { waterRow } from './shaft-water.js';
import { drawRideAir } from './ride-air.js';
import { drawRideEvents } from './ride-events.js';
import { sceneWithoutFight } from './ride-fight.js';
import { drawArrivingUnderside } from './underside.js';
import { bandLook, drawRideFronts, drawZoneBand } from './zone-band.js';
import { drawWash } from './ride-wash.js';
import { arrivalRow, rideCameras, rideLayout } from './ride-layout.js';
import { drawRideShow } from './ride-show.js';
import { drawSkyAhead } from './ride-sky-ahead.js';
import { drawSkyAbove } from './band-top.js';
import { drawArrivingSky, footLine, kitLine } from './arrival-kit.js';
import { zoneOnRide } from './zone-kit.js';

const skyOf = (art) => art?.shaft?.arrivalSky ?? 0;

// a ride down out of a cave onto the zone ahead (`arrivalSky`) draws that zone first, behind the
// shaft's pictures, with its far sky going on `arrivalSky` rows over it, so it rises in under the
// cave's ragged lip with sky in every gap of it
function drawArrivalUnder(painter, { view, scene, ride, layout, art }) {
  const rows = skyOf(art);
  if (rows <= 0) {
    return;
  }

  const cameraX = ride.to.cameraX;
  const top = layout.direction * (layout.scroll - layout.travel);
  const index = scene.game.stage.zoneIndex + 1;

  drawSkyAbove(painter, { scene, index, cameraX, top, rows });
  drawZoneBand(painter, { view, scene, cameraX, offsetY: top, waiting: true });
}

// the zone left and the zone ahead; a lift leaves the zone below and climbs to the zone above, a
// fall the other way round, through the hole its floor left
function drawBands(painter, { view, scene, ride, layout, art }) {
  const openAir = Boolean(art?.openAir);
  const { scroll, direction, travel } = layout;
  const index = scene.game.stage.zoneIndex;
  const [fromX, toX] = rideCameras(ride, art);
  const zones = [
    zoneOnRide(scene, index, { cameraX: fromX, offsetY: direction * scroll }),
    zoneOnRide(scene, index + 1, { cameraX: toX, offsetY: direction * (scroll - travel) }),
  ];
  // the zone ahead of a ride out of a cave is drawn first, behind the shaft (drawArrivalUnder)
  const bands = skyOf(art) > 0 ? zones.slice(0, 1) : zones;
  const lines = [
    footLine({ art, offsetY: zones[0].offsetY }),
    kitLine({ ride, art, offsetY: zones[1].offsetY }),
  ];
  bands.forEach((zone, i) => {
    const look = bandLook(art, { isAhead: i === 1, cutLine: lines[i] });
    drawZoneBand(painter, { view, scene, ...zone, ...look });
  });

  painter.context.setTransform(RENDER_SCALE, 0, 0, RENDER_SCALE, 0, 0);
  drawArrivingUnderside(painter, { art, scene, direction, zone: zones[1] });

  if (!openAir) {
    const [lower, upper] = direction > 0 ? zones : [...zones].reverse();
    drawJoins(painter, { scene, ride, lower, upper, art });
  }

  drawCounterweight(painter, { art, progress: layout.progress, colors: rideColors(scene.theme) });
  drawDroppedFloor(painter, { scene, ride, art, zone: zones[0], scroll });

  return zones;
}

// a ride between two zones: the shaft's far plates and walls, the zone left and the zone ahead
// scrolling past, the heroes on their carrier, and what passes close in front of them
export function drawRide(painter, { view, scene }) {
  const { game, backdrop } = scene;
  const ride = game.stage.exit;
  const art = backdrop.rides?.[ride.art] ?? null;
  const layout = rideLayout(ride, art);
  const { progress } = layout;
  layout.tick = game.tickCount;
  layout.water = waterRow(art?.shaft, progress);
  layout.aside = riderDrift(ride);
  layout.halo = backdrop.zoneScenes?.halo ?? null;

  painter.context.setTransform(RENDER_SCALE, 0, 0, RENDER_SCALE, 0, 0);
  painter.use(rideColors(scene.theme).shaft).rect(0, 0, VIEW_WIDTH, VIEW_HEIGHT);
  drawPlates(painter, { art, progress, scene, ride });
  if (art?.openAir) {
    drawOpenSky(painter, { view, scene, ride, art, progress });
  }

  drawArrivalUnder(painter, { view, scene, ride, layout, art });
  drawSkyAhead(painter, { scene, ride, art, layout });
  drawShaft(painter, { art, layout, plane: 'back', below: arrivalRow(ride, art, layout) });
  drawArrivingSky(painter, { view, scene, ride, art, progress, layout });
  const road = sceneWithoutFight(scene, ride);
  const zones = drawBands(painter, { view, scene: road, ride, layout, art });
  drawShaft(painter, { art, layout, plane: 'join' });
  drawLurkers(painter, { view, scene, ride, art, layout });
  drawRideShow(painter, { scene, ride, art, layout, plane: 'far' });

  drawRiders(painter, { view, scene, ride, art, layout });
  drawRideFronts(painter, { scene, ride, art, zones });
  drawRideLife(painter, { scene, ride, art, progress, colors: rideColors(scene.theme) });
  drawRideEvents(painter, { scene, art, layout });

  drawRideAir(painter, { scene, art, progress, layout });
  drawShaft(painter, { art, layout, plane: 'front' });
  drawRideShow(painter, { scene, ride, art, layout, plane: 'near' });
  drawWash(painter, { art, progress, colors: rideColors(scene.theme) });
}
