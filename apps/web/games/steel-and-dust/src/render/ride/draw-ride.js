import { RENDER_SCALE, VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import {
  rideDirection,
  rideProgress,
  riderDrift,
  riderFloor,
} from '../../sim/stage/ride-motion.js';
import { createCameraTransform } from '../camera-transform.js';
import { drawFighters } from '../draw-fighters.js';
import { drawPlayerTags } from '../fighters/player-tags.js';
import { drawCarrier } from './carrier.js';
import { rideColors } from './ride-colors.js';
import { drawSlabs } from './fall.js';
import { drawRideLife, drawUnderRiders } from './ride-life.js';
import { drawLiftOpening, drawSeam } from './seams.js';
import { drawPlates, drawShaft } from './shaft.js';
import { drawZoneBand } from './zone-band.js';

// how far the picture has scrolled: a screen and the shaft between the two zones, all told
function rideLayout(ride, art) {
  const shaftHeight = art?.shaft.height ?? 0;
  const progress = rideProgress(ride);
  const travel = VIEW_HEIGHT + shaftHeight;

  return {
    progress,
    travel,
    shaftHeight,
    scroll: Math.round(progress * travel),
    direction: rideDirection(ride),
  };
}

const kitOfZone = (scene, index) => {
  const kit = scene.backdrop.tiles?.kits[scene.mission.zones[index]?.tiles?.kit];

  return kit?.ready ? kit.image : null;
};

// how far the courses carried under a zone reach into the shaft
const SEAM_DEPTH = 64;

const holeOnScreen = (ride) => ({
  from: ride.from.screenX,
  to: ride.from.screenX + ride.carrier.width,
});

// where the zones meet the shaft their ground runs on into it, and a lift comes up through an
// opening in the zone above
function drawJoins(painter, { scene, ride, lower, upper }) {
  const shade = rideColors(scene.theme).wash;
  const gap = ride.kind === 'fall' ? holeOnScreen(ride) : null;
  const edge = upper.offsetY + VIEW_HEIGHT;
  drawSeam(painter, { kit: upper.kit, cameraX: upper.cameraX, edge, below: true, gap, shade });
  drawSeam(painter, { kit: lower.kit, cameraX: lower.cameraX, edge: lower.offsetY, below: false });

  if (ride.kind === 'lift') {
    const top = upper.offsetY + ride.to.floor;
    const bottom = Math.min(VIEW_HEIGHT, edge + SEAM_DEPTH);
    const colors = rideColors(scene.theme);
    const deck = { x: ride.carrier.x - ride.to.cameraX, width: ride.carrier.width };
    drawLiftOpening(painter, { kit: upper.kit, deck, top, bottom, colors });
  }
}

// the zone left and the zone ahead; a lift leaves the zone below and climbs to the zone above, a
// fall the other way round, through the hole its floor left
function drawBands(painter, { view, scene, ride, layout }) {
  const { scroll, direction, travel } = layout;
  const index = scene.game.stage.zoneIndex;
  const zones = [
    { cameraX: ride.from.cameraX, offsetY: direction * scroll, kit: kitOfZone(scene, index) },
    {
      cameraX: ride.to.cameraX,
      offsetY: direction * (scroll - travel),
      kit: kitOfZone(scene, index + 1),
    },
  ];
  for (const zone of zones) {
    drawZoneBand(painter, { view, scene, ...zone });
  }

  painter.context.setTransform(RENDER_SCALE, 0, 0, RENDER_SCALE, 0, 0);
  const [lower, upper] = direction > 0 ? zones : [...zones].reverse();
  drawJoins(painter, { scene, ride, lower, upper });
}

function swayOf(carrier, tick) {
  const { amount = 0, period = 90 } = carrier?.sway ?? {};

  return Math.round(amount * Math.sin((tick / period) * Math.PI * 2));
}

// the carrier under the heroes, a lift's lotus glowing all the way up
function drawRidersCarrier(painter, { scene, ride, art, progress, offsetY }) {
  const spot = {
    ...ride.carrier,
    floor: ride.to.floor + (ride.kind === 'fall' ? Math.round(progress * 30) : 0),
  };
  const look = { lit: ride.kind === 'lift', skyY: -offsetY - 8 };
  drawCarrier(painter, { carrier: art.carrier, spot, look, colors: rideColors(scene.theme) });

  painter.context.save();
  painter.context.setTransform(RENDER_SCALE, 0, 0, RENDER_SCALE, 0, 0);
  drawUnderRiders(painter, { ride, colors: rideColors(scene.theme) });
  painter.context.restore();
}

// the heroes stay where they stood on the screen, on their carrier, while the zones scroll past
function drawRiders(painter, { view, scene, ride, art, progress }) {
  const { game } = scene;
  const offsetY = riderFloor(ride) - ride.to.floor;
  const sway = swayOf(art?.carrier, ride.time);
  const setLayer = createCameraTransform(painter.context, game, offsetY);
  setLayer(-ride.to.cameraX + sway + riderDrift(ride), true);

  if (art) {
    drawRidersCarrier(painter, { scene, ride, art, progress, offsetY });
  }

  if (ride.kind === 'fall') {
    const kit = scene.backdrop.tiles?.kits[ride.kit];
    drawSlabs(painter, {
      ride,
      kit: kit?.ready ? kit.image : null,
      count: art?.carrier.slabs ?? 0,
    });
  }

  drawFighters(painter, { game, view, cameraX: ride.to.cameraX });
  drawPlayerTags(painter, game);
}

// the light dims as the heroes go down out of it (`wash`, how dark at the bottom), and is back
// as they land
function drawWash(painter, { art, progress, colors }) {
  if (!art?.wash) {
    return;
  }

  const strength = art.wash * Math.sin(Math.PI * progress);
  painter.alpha(strength).use(colors.wash).rect(0, 0, VIEW_WIDTH, VIEW_HEIGHT);
  painter.alpha(1);
}

// a ride between two zones: the shaft's far plates and walls, the zone left and the zone ahead
// scrolling past, the heroes on their carrier, and what passes close in front of them
export function drawRide(painter, { view, scene }) {
  const { game, backdrop } = scene;
  const ride = game.stage.exit;
  const art = backdrop.rides?.[ride.art] ?? null;
  const layout = rideLayout(ride, art);
  const { progress } = layout;
  const colors = rideColors(scene.theme);

  painter.context.setTransform(RENDER_SCALE, 0, 0, RENDER_SCALE, 0, 0);
  painter.use(colors.shaft).rect(0, 0, VIEW_WIDTH, VIEW_HEIGHT);
  drawPlates(painter, { progress, scene, ride });
  drawShaft(painter, { art, layout, plane: 'back' });
  drawBands(painter, { view, scene, ride, layout });

  drawRiders(painter, { view, scene, ride, art, progress });
  drawRideLife(painter, { scene, ride, progress, colors });

  drawShaft(painter, { art, layout, plane: 'front' });
  drawWash(painter, { art, progress, colors });
}
