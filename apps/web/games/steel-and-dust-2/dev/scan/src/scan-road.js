import { scanData } from './data/scan-data.js';
import { openRoad } from './open-road.js';
import { planRides } from './plan-rides.js';
import { planShots } from './plan-shots.js';
import { takeShot } from './take-shot.js';

// `npm run scene:scan` calls these from outside the page, one short call a picture
export function createScan(ready) {
  let road = null;

  return {
    async open(options) {
      road = await openRoad(ready, options);
      const data = scanData(road);

      return { ...planShots(road.mission, { ...options, rides: planRides(road) }), data };
    },

    take: (shot) => takeShot(road, shot),
  };
}
