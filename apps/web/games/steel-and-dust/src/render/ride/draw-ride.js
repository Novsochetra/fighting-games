import { RENDER_SCALE, VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { riderDrift, riderFloor } from '../../sim/stage/ride-motion.js';
import { windState } from '../../sim/stage/wind.js';
import { createCameraTransform } from '../camera-transform.js';
import { drawFighters } from '../draw-fighters.js';
import { drawPlayerTags } from '../fighters/player-tags.js';
import { drawCarrier } from './carrier.js';
import { rideColors } from './ride-colors.js';
import { drawSlabs } from './fall.js';
import { drawRideLife, drawUnderRiders } from './ride-life.js';
import { drawOpenSky } from './open-sky.js';
import { drawHoleShaft, drawLiftOpening, drawSeam } from './seams.js';
import { drawPlates, drawShaft } from './shaft.js';
import { drawRideAir } from './ride-air.js';
import { drawArrivingUnderside } from './underside.js';
import { drawArrivingFronts, drawBandFronts, drawZoneBand } from './zone-band.js';
import { arrivalRow, rideLayout } from './ride-layout.js';

const kitOfZone = (scene, index) => {
  const kit = scene.backdrop.tiles?.kits[scene.mission.zones[index]?.tiles?.kit];

  return kit?.ready ? kit.image : null;
};

// how far the courses carried under a zone reach into the shaft
const SEAM_DEPTH = 64;

// where the floor the heroes fell through was, on the screen of the zone left
const holeOnScreen = (ride) => ({
  from: ride.from.screenX,
  to: ride.from.screenX + ride.carrier.width,
});

// where the zones meet the shaft their ground runs on into it, and a lift comes up through an
// opening in the zone above; under open sky (`openAir`) the shaft's own plates meet them instead
function drawJoins(painter, { scene, ride, lower, upper, art }) {
  const colors = rideColors(scene.theme);
  const gap = ride.kind === 'fall' ? holeOnScreen(ride) : null;
  const edge = upper.offsetY + VIEW_HEIGHT;

  const shade = colors.wash;
  drawSeam(painter, { kit: upper.kit, cameraX: upper.cameraX, edge, below: true, gap, shade });
  drawSeam(painter, { kit: lower.kit, cameraX: lower.cameraX, edge: lower.offsetY, below: false });
  drawHoleShaft(painter, { picture: art?.holeShaft, gap, edge });

  if (ride.kind === 'lift' && ride.opening !== false) {
    const top = upper.offsetY + ride.to.floor;
    const bottom = Math.min(VIEW_HEIGHT, edge + SEAM_DEPTH);
    const deck = { x: ride.carrier.x - ride.to.cameraX, width: ride.carrier.width };
    const opening = { kit: upper.kit, deck, top, bottom, colors, art: art?.opening };
    drawLiftOpening(painter, opening);
  }
}

// the zone left and the zone ahead; a lift leaves the zone below and climbs to the zone above, a
// fall the other way round, through the hole its floor left
function drawBands(painter, { view, scene, ride, layout, art }) {
  const openAir = Boolean(art?.openAir);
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
  const grounded = Boolean(art?.carryLayers);
  zones.forEach((zone) => drawZoneBand(painter, { view, scene, ...zone, openAir, grounded }));

  painter.context.setTransform(RENDER_SCALE, 0, 0, RENDER_SCALE, 0, 0);
  drawArrivingUnderside(painter, { art, scene, direction, zone: zones[1] });

  if (!openAir) {
    const [lower, upper] = direction > 0 ? zones : [...zones].reverse();
    drawJoins(painter, { scene, ride, lower, upper, art });
  }

  return zones;
}

function swayOf(carrier, tick) {
  const { amount = 0, period = 90 } = carrier?.sway ?? {};

  return Math.round(amount * Math.sin((tick / period) * Math.PI * 2));
}

// the carrier under the heroes, a lift's lotus glowing all the way up
function drawRidingCarrier(painter, { scene, ride, art, progress, offsetY }) {
  const { game } = scene;
  const colors = rideColors(scene.theme);
  const spot = {
    ...ride.carrier,
    floor: ride.to.floor + (ride.kind === 'fall' ? Math.round(progress * 30) : 0),
  };
  const look = {
    lit: ride.kind === 'lift',
    progress,
    skyY: -offsetY - 8,
    tick: game.tickCount,
    gusting: windState(game).phase === 'gusting',
  };
  drawCarrier(painter, { carrier: art.carrier, spot, look, colors });

  painter.context.save();
  painter.context.setTransform(RENDER_SCALE, 0, 0, RENDER_SCALE, 0, 0);
  drawUnderRiders(painter, { ride, colors });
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
    drawRidingCarrier(painter, { scene, ride, art, progress, offsetY });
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
  layout.tick = game.tickCount;

  painter.context.setTransform(RENDER_SCALE, 0, 0, RENDER_SCALE, 0, 0);
  painter.use(rideColors(scene.theme).shaft).rect(0, 0, VIEW_WIDTH, VIEW_HEIGHT);
  drawPlates(painter, { art, progress, scene, ride });
  if (art?.openAir) {
    drawOpenSky(painter, { view, scene, ride, art, progress });
  }

  drawShaft(painter, { art, layout, plane: 'back', below: arrivalRow(ride, art, layout) });
  const zones = drawBands(painter, { view, scene, ride, layout, art });

  drawRiders(painter, { view, scene, ride, art, progress });
  if (art?.carryFronts) {
    drawBandFronts(painter, { scene, ...zones[0] });
    drawArrivingFronts(painter, { scene, ride, zone: zones[1] });
  }

  drawRideLife(painter, { scene, ride, art, progress, colors: rideColors(scene.theme) });

  drawRideAir(painter, { scene, art, progress });
  drawShaft(painter, { art, layout, plane: 'front' });
  drawWash(painter, { art, progress, colors: rideColors(scene.theme) });
}
