import { riderDrift, riderFloor } from '../../sim/stage/ride-motion.js';
import { swingOf } from '../../sim/stage/ride-swing.js';
import { createCameraTransform } from '../camera-transform.js';
import { drawFighters } from '../draw-fighters.js';
import { drawPlayerTags } from '../fighters/player-tags.js';
import { bracesInZone } from './carrier.js';
import { drawSlabs } from './fall.js';
import { drawFloorStones } from './floor-stones.js';
import { isAloft, sagUnder } from './framed-floor.js';
import { rideColors } from './ride-colors.js';
import { drawFightOver, gameAboard } from './ride-fight.js';
import { carrierBob, carrierTilt, lowerAt, swayOf } from './ride-layout.js';
import { drawSack } from './ride-sack-art.js';
import { shadeOfRiders } from './ride-shade.js';
import { drawRidingCarrier } from './riding-carrier.js';

const ridesCarrier = (art, ride) => Boolean(art) && !bracesInZone(art, ride);

const riderOffset = (ride, art) =>
  riderFloor(ride) -
  ride.to.floor +
  sagUnder(art, ride) +
  carrierBob(art?.carrier.bob, ride.time) +
  swingOf(ride).dip;

function tippedOf(ride, art) {
  const tilt = carrierTilt(art?.carrier, ride);

  return tilt ? { lowerAt: lowerAt(ride.carrier, tilt) } : {};
}

// the heroes stay where they stood on the screen, on their carrier, while the zones scroll past
export function drawRiders(painter, { view, scene, ride, art, layout }) {
  const { game } = scene;
  const offsetY = riderOffset(ride, art);
  const sway = swayOf(art?.carrier, ride.time) + swingOf(ride).aside;
  const aside = sway + riderDrift(ride);
  const setLayer = createCameraTransform(painter.context, game, offsetY);
  setLayer(-ride.to.cameraX + aside, true);

  const tipped = tippedOf(ride, art);
  if (ridesCarrier(art, ride)) {
    drawRidingCarrier(painter, { scene, ride, art, layout, offsetY, sway, ...tipped });
  }

  if (ride.kind === 'fall') {
    const kit = scene.backdrop.tiles?.kits[ride.kit];
    drawSlabs(painter, {
      ride,
      kit: kit?.ready ? kit.image : null,
      count: art?.carrier.slabs ?? 0,
    });
  }

  drawFloorStones(painter, { art, ride, layout, scene, plane: 'back' });

  // a fight's dimmed world and its loot are laid by the screen's own edges, wherever the deck is
  const cameraX = ride.to.cameraX - (ride.fights ? aside : 0);
  drawSack(painter, { ride, art, colors: rideColors(scene.theme) });
  drawFighters(painter, {
    game: gameAboard(game, ride),
    view,
    cameraX,
    aloft: isAloft(art, ride),
    shade: shadeOfRiders(ride, art, layout),
    ...tipped,
  });
  drawFloorStones(painter, { art, ride, layout, scene, plane: 'front' });
  drawFightOver(painter, { game, view, ride });
  drawPlayerTags(painter, game);
}
