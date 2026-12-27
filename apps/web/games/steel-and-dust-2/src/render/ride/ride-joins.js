import { VIEW_HEIGHT } from '../../config.js';
import { drawLipUnder } from './framed-floor.js';
import { rideColors } from './ride-colors.js';
import { drawBlockSeam } from './seam-blocks.js';
import { drawHoleShaft, drawLiftOpening, drawSeam } from './seams.js';
import { drawStripSeam } from './strip-seam.js';

// how far the courses carried under a zone reach into the shaft
const SEAM_DEPTH = 64;

const holeOnScreen = (ride) => ({
  from: ride.from.screenX,
  to: ride.from.screenX + ride.carrier.width,
});

function drawZoneSeam(painter, { zone, below, gap, shade, terrain }) {
  const { kit, wall, strip, cameraX, offsetY } = zone;
  if (wall) {
    drawBlockSeam(painter, wall, { cameraX, offsetY, below, gap, terrain });

    return;
  }

  const edge = below ? offsetY + VIEW_HEIGHT : offsetY;
  if (strip) {
    drawStripSeam(painter, strip, { cameraX, edge, below, gap });

    return;
  }

  drawSeam(painter, { kit, cameraX, edge, below, gap, shade });
}

// what the hole's sides show under the zone the heroes fall out of
function drawHole(painter, { ride, zoneTop, art, gap }) {
  drawHoleShaft(painter, { picture: art?.holeShaft, gap, edge: zoneTop + VIEW_HEIGHT });
  if (art?.breaks?.lip) {
    drawLipUnder(painter, { floor: art.breaks, ride, zoneTop });
  }
}

// the zone below may have no course of stone laid over its top (`seams: 'under'`): one under open
// sky, where it would hang across the sky as a band, or one whose own wall goes on up as the shaft;
// the zone above still shows its underside
function drawSeams(painter, { ride, lower, upper, art, shade, terrain }) {
  const seams = art?.shaft?.seams ?? true;
  if (!seams) {
    return;
  }

  const gap = ride.kind === 'fall' ? holeOnScreen(ride) : null;
  drawZoneSeam(painter, { zone: upper, below: true, gap, shade, terrain });
  if (seams !== 'under') {
    drawZoneSeam(painter, { zone: lower, below: false });
  }

  drawHole(painter, { ride, zoneTop: upper.offsetY, art, gap });
}

export function drawJoins(painter, { scene, ride, lower, upper, art }) {
  const colors = rideColors(scene.theme);
  const { terrain } = scene.game ?? {};
  drawSeams(painter, { ride, lower, upper, art, shade: colors.wash, terrain });

  if (ride.kind === 'lift' && ride.opening !== false) {
    const edge = upper.offsetY + VIEW_HEIGHT;
    const top = upper.offsetY + ride.to.floor;
    const bottom = Math.min(VIEW_HEIGHT, edge + SEAM_DEPTH);
    const deck = { x: ride.carrier.x - ride.to.cameraX, width: ride.carrier.width };
    const opening = { kit: upper.kit, deck, top, bottom, colors, art: art?.opening };
    drawLiftOpening(painter, opening);
  }
}
