import { RENDER_SCALE } from '../../config.js';
import { drawBatRise } from './bat-rise.js';
import { drawDarkFall } from './dark-fall.js';

const SHOWS = { batRise: drawBatRise, darkFall: drawDarkFall };

// what a ride's own `show` plays round the heroes, by `plane`: behind them (`far`) and before (`near`)
export function drawRideShow(painter, { art, ...stage }) {
  const draw = SHOWS[art?.show?.kind];
  if (!draw) {
    return;
  }

  const { context } = painter;
  context.save();
  context.setTransform(RENDER_SCALE, 0, 0, RENDER_SCALE, 0, 0);
  draw(painter, { ...stage, art, show: art.show });
  context.restore();
}
