import { VIEW_HEIGHT, VIEW_WIDTH } from '../../../src/config.js';
import { rideZoneId } from '../../tour/src/marks/mark-places.js';
import { seekRide } from '../../tour/src/timeline/ride-preview.js';
import { rideArt, rideHeight, shareAt } from '../../tour/src/timeline/ride-space.js';
import { rideName, rideStretches } from '../../tour/src/timeline/road.js';
import { stopsAlong } from './camera-stops.js';

function rideZone({ mission }, { zone, height }) {
  const [left, ahead] = mission.zones.slice(zone, zone + 2);

  return {
    id: rideZoneId(zone),
    name: `${rideName(left.exit)} to ${ahead.label}`,
    ...{ left: 0, right: VIEW_WIDTH, top: 0, bottom: height },
    ownSpace: true,
  };
}

// a ride is a picture as tall as its way; where the screen stands on it depends on how far the ride
// is, so each of its pictures is taken at a share of the ride. It is drawn whole or not at all, with
// no plain or ground picture
function planRide(road, { zone }) {
  const { game, mission, backdrop } = road;
  seekRide(game, mission, { zone, share: 0 });

  const ride = game.stage.exit;
  const art = rideArt(backdrop, ride);
  const height = rideHeight(ride, art);
  const shots = stopsAlong({ from: 0, to: height, screen: VIEW_HEIGHT }).map((top) => ({
    ...{ zone: rideZoneId(zone), kind: 'full', x: 0, y: top },
    ...{ width: VIEW_WIDTH, height: VIEW_HEIGHT },
    share: shareAt(ride, art, top),
  }));

  return { zone: rideZone(road, { zone, height }), shots };
}

export const planRides = (road) =>
  rideStretches(road.mission).map((stretch) => planRide(road, stretch));
