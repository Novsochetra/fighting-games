import { drawBcFall } from './bc-fall.js';
import { drawBcFireflies } from './bc-fireflies.js';
import { drawFlights } from './bc-flight.js';
import { drawFlutters } from './bc-flutter.js';
import { drawPerches } from './bc-perch.js';

export const BC_AMBIENT = {
  bcFlight: { draw: drawFlights, color: null },
  bcPerch: { draw: drawPerches, color: null },
  bcFlutter: { draw: drawFlutters, color: null },
  bcFireflies: { draw: drawBcFireflies, color: null },
  bcFall: { draw: drawBcFall, color: null },
};
