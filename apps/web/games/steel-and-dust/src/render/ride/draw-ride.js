import { RENDER_SCALE, VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { riderDrift, riderFloor } from '../../sim/stage/ride-motion.js';
import { windState } from '../../sim/stage/wind.js';
import { createCameraTransform } from '../camera-transform.js';
import { drawFighters } from '../draw-fighters.js';
import { drawPlayerTags } from '../fighters/player-tags.js';
import { drawCarrier } from './carrier.js';
import { drawCounterweight } from './counterweight.js';
import { rideColors } from './ride-colors.js';
import { drawSlabs } from './fall.js';
import { drawRideLife, drawUnderRiders } from './ride-life.js';
import { drawOpenSky } from './open-sky.js';
import { drawJoins } from './ride-joins.js';
import { drawPlates, drawShaft } from './shaft.js';
import { drawRideAir } from './ride-air.js';
import { drawRideEvents } from './ride-events.js';
import { drawArrivingUnderside } from './underside.js';
import { drawArrivingFronts, drawBandFronts, drawZoneBand } from './zone-band.js';
import { arrivalRow, rideLayout, ropeSkyRow } from './ride-layout.js';
import { drawSkyAbove } from './band-top.js';
import { drawArrivingSky, kitLine } from './arrival-kit.js';

const kitOfZone = (scene, index) => {
  const kit = scene.backdrop.tiles?.kits[scene.mission.zones[index]?.tiles?.kit];

  return kit?.ready ? kit.image : null;
};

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
  const zones = [
    { cameraX: ride.from.cameraX, offsetY: direction * scroll, kit: kitOfZone(scene, index) },
    {
      cameraX: ride.to.cameraX,
      offsetY: direction * (scroll - travel),
      kit: kitOfZone(scene, index + 1),
    },
  ];
  const grounded = Boolean(art?.carryLayers);
  // the zone ahead of a ride out of a cave is drawn first, behind the shaft (drawArrivalUnder)
  const bands = skyOf(art) > 0 ? zones.slice(0, 1) : zones;
  const line = kitLine({ ride, art, offsetY: zones[1].offsetY });
  bands.forEach((zone, i) => {
    const look = { openAir, grounded, kitLine: i === 1 ? line : null };
    drawZoneBand(painter, { view, scene, ...zone, ...look });
  });

  painter.context.setTransform(RENDER_SCALE, 0, 0, RENDER_SCALE, 0, 0);
  drawArrivingUnderside(painter, { art, scene, direction, zone: zones[1] });

  if (!openAir) {
    const [lower, upper] = direction > 0 ? zones : [...zones].reverse();
    drawJoins(painter, { scene, ride, lower, upper, art });
  }

  drawCounterweight(painter, { art, progress: layout.progress, colors: rideColors(scene.theme) });

  return zones;
}

function swayOf(carrier, tick) {
  const { amount = 0, period = 90 } = carrier?.sway ?? {};

  return Math.round(amount * Math.sin((tick / period) * Math.PI * 2));
}

// the carrier under the heroes, a lift's lotus glowing all the way up
function drawRidingCarrier(painter, { scene, ride, art, layout, offsetY }) {
  const { progress } = layout;
  const { game } = scene;
  const colors = rideColors(scene.theme);
  const spot = {
    ...ride.carrier,
    floor: ride.to.floor + (ride.kind === 'fall' ? Math.round(progress * 30) : 0),
  };
  const look = {
    halo: scene.backdrop.zoneScenes?.halo ?? null,
    fx: scene.backdrop.zoneScenes?.fx ?? null,
    lit: ride.kind === 'lift',
    progress,
    skyY: ropeSkyRow(art.carrier, { layout, offsetY }),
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
function drawRiders(painter, { view, scene, ride, art, layout }) {
  const { game } = scene;
  const offsetY = riderFloor(ride) - ride.to.floor;
  const sway = swayOf(art?.carrier, ride.time);
  const setLayer = createCameraTransform(painter.context, game, offsetY);
  setLayer(-ride.to.cameraX + sway + riderDrift(ride), true);

  if (art) {
    drawRidingCarrier(painter, { scene, ride, art, layout, offsetY });
  }

  if (ride.kind === 'fall') {
    const kit = scene.backdrop.tiles?.kits[ride.kit];
    drawSlabs(painter, {
      ride,
      kit: kit?.ready ? kit.image : null,
      count: art?.carrier.slabs ?? 0,
    });
  }

  // only the heroes ride; whoever already waits in the zone ahead is drawn there, in its band
  const riders = game.fighters.filter((fighter) => fighter.side === 'player');
  drawFighters(painter, { game: { ...game, fighters: riders }, view, cameraX: ride.to.cameraX });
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
  layout.halo = backdrop.zoneScenes?.halo ?? null;

  painter.context.setTransform(RENDER_SCALE, 0, 0, RENDER_SCALE, 0, 0);
  painter.use(rideColors(scene.theme).shaft).rect(0, 0, VIEW_WIDTH, VIEW_HEIGHT);
  drawPlates(painter, { art, progress, scene, ride });
  if (art?.openAir) {
    drawOpenSky(painter, { view, scene, ride, art, progress });
  }

  drawArrivalUnder(painter, { view, scene, ride, layout, art });
  drawShaft(painter, { art, layout, plane: 'back', below: arrivalRow(ride, art, layout) });
  drawArrivingSky(painter, { view, scene, ride, art, progress, layout });
  const zones = drawBands(painter, { view, scene, ride, layout, art });

  drawRiders(painter, { view, scene, ride, art, layout });
  if (art?.carryFronts) {
    drawBandFronts(painter, { scene, ...zones[0] });
    drawArrivingFronts(painter, { scene, ride, zone: zones[1] });
  }

  drawRideLife(painter, { scene, ride, art, progress, colors: rideColors(scene.theme) });
  drawRideEvents(painter, { scene, art, layout });

  drawRideAir(painter, { scene, art, progress, layout });
  drawShaft(painter, { art, layout, plane: 'front' });
  drawWash(painter, { art, progress, colors: rideColors(scene.theme) });
}
