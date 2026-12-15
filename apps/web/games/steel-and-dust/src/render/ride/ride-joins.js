import { VIEW_HEIGHT } from '../../config.js';
import { rideColors } from './ride-colors.js';
import { drawHoleShaft, drawLiftOpening, drawSeam } from './seams.js';

// how far the courses carried under a zone reach into the shaft
const SEAM_DEPTH = 64;

const holeOnScreen = (ride) => ({
  from: ride.from.screenX,
  to: ride.from.screenX + ride.carrier.width,
});

// the zone below may have no course of stone laid over its top (`seams: 'under'`): one under open
// sky, where it would hang across the sky as a band, or one whose own wall goes on up as the shaft;
// the zone above still shows its underside
function drawSeams(painter, { ride, lower, upper, art, shade }) {
  const seams = art?.shaft?.seams ?? true;
  if (!seams) {
    return;
  }

  const gap = ride.kind === 'fall' ? holeOnScreen(ride) : null;
  const edge = upper.offsetY + VIEW_HEIGHT;
  drawSeam(painter, { kit: upper.kit, cameraX: upper.cameraX, edge, below: true, gap, shade });
  if (seams !== 'under') {
    drawSeam(painter, { kit: lower.kit, cameraX: lower.cameraX, edge: lower.offsetY });
  }

  drawHoleShaft(painter, { picture: art?.holeShaft, gap, edge });
}

export function drawJoins(painter, { scene, ride, lower, upper, art }) {
  const colors = rideColors(scene.theme);
  drawSeams(painter, { ride, lower, upper, art, shade: colors.wash });

  if (ride.kind === 'lift' && ride.opening !== false) {
    const edge = upper.offsetY + VIEW_HEIGHT;
    const top = upper.offsetY + ride.to.floor;
    const bottom = Math.min(VIEW_HEIGHT, edge + SEAM_DEPTH);
    const deck = { x: ride.carrier.x - ride.to.cameraX, width: ride.carrier.width };
    const opening = { kit: upper.kit, deck, top, bottom, colors, art: art?.opening };
    drawLiftOpening(painter, opening);
  }
}
