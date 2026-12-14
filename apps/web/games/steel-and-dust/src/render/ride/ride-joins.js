import { VIEW_HEIGHT } from '../../config.js';
import { rideColors } from './ride-colors.js';
import { drawHoleShaft, drawLiftOpening, drawSeam } from './seams.js';

// how far the courses carried under a zone reach into the shaft
const SEAM_DEPTH = 64;

const holeOnScreen = (ride) => ({
  from: ride.from.screenX,
  to: ride.from.screenX + ride.carrier.width,
});

export function drawJoins(painter, { scene, ride, lower, upper, art }) {
  const colors = rideColors(scene.theme);
  const gap = ride.kind === 'fall' ? holeOnScreen(ride) : null;
  const edge = upper.offsetY + VIEW_HEIGHT;

  if (art?.shaft?.seams !== false) {
    const shade = colors.wash;
    drawSeam(painter, { kit: upper.kit, cameraX: upper.cameraX, edge, below: true, gap, shade });
    drawSeam(painter, {
      kit: lower.kit,
      cameraX: lower.cameraX,
      edge: lower.offsetY,
      below: false,
    });
    drawHoleShaft(painter, { picture: art?.holeShaft, gap, edge });
  }

  if (ride.kind === 'lift' && ride.opening !== false) {
    const top = upper.offsetY + ride.to.floor;
    const bottom = Math.min(VIEW_HEIGHT, edge + SEAM_DEPTH);
    const deck = { x: ride.carrier.x - ride.to.cameraX, width: ride.carrier.width };
    const opening = { kit: upper.kit, deck, top, bottom, colors, art: art?.opening };
    drawLiftOpening(painter, opening);
  }
}
