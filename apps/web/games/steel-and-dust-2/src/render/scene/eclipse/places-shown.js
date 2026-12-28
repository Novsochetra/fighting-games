import { sceneSpan } from '../zone-scenes.js';
import { rideCameras, rideLayout } from '../../ride/ride-layout.js';

const EVERYWHERE = { from: -Infinity, to: Infinity };

// where the road stands on the screen: as the camera has it, or, on a ride, the zone left and the zone ahead
// each where it scrolls past
export function placesShown({ game, mission, backdrop, cameraX }) {
  const ride = game.stage?.exit?.phase === 'ride' ? game.stage.exit : null;
  if (!ride) {
    return [{ ...EVERYWHERE, cameraX, offsetY: 0 }];
  }

  const art = backdrop.rides?.[ride.art] ?? null;
  const { direction, scroll, travel } = rideLayout(ride, art);
  const [fromX, toX] = rideCameras(ride, art);
  const index = game.stage.zoneIndex;

  return [
    { ...sceneSpan(mission, index), cameraX: fromX, offsetY: direction * scroll },
    { ...sceneSpan(mission, index + 1), cameraX: toX, offsetY: direction * (scroll - travel) },
  ];
}
