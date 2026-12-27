import { VIEW_WIDTH } from '../../config.js';
import { GALLERY_AIR } from './preah-khan-gallery-air.js';

// `shiftX`: where a layer's left edge stands on the screen with the camera at the zone's left wall
const layer = (name, parallax, shiftX, own) => ({
  ...{ name: `gallery/${name}`, parallax, shiftX, anchor: 'zone', once: true, fade: true },
  ...{ ride: false, ...own },
});

// a column of the last tower, an offset from the zone's left wall: the two skies change there on one line, and the tower is
// closed on it from the top of the screen to the road
const TOWER = 1028;
const evening = (name) => ({ name: `gallery/${name}`, parallax: 0.03, shiftX: -150 });
// the strokes on the court's water rock a pixel to and fro
const RIPPLE = { name: 'gallery/evening-court-ripple', x: 0, y: 118, frames: 4, period: 26 };

// the camera's way from the last tower's coming in to where one sees past it
const AN_HOUR_LATER = [668, 742];

export const GALLERY_SCENE = {
  pool: 'hall',
  // the water before the stones turns with that behind them; its place is told by the middle of the screen
  poolTurn: AN_HOUR_LATER.map((camera) => camera + VIEW_WIDTH / 2),
  // the storm, the last strip of evening under it and the flooded court are ChatGPT's own (`pk_hall_painted_sky.py`,
  // `pk_hall_painted_court.py`), in the tones the stones before them are painted in: no wash and no haze lies over them
  plate: evening('evening-early'),
  // the sun comes out under the storm as he walks from the landing to the split tower, whose screen has it whole. Then the moat's
  // own evening comes up, on the very spot of the sky it has past the last tower: so its sun is behind that from the first
  later: [
    { ...evening('evening'), turn: [60, 235] },
    { name: 'moat/evening', parallax: 0.03, shiftX: -46, turn: AN_HOUR_LATER },
  ],
  layers: [
    layer('evening-court', 0.25, 0, { flow: RIPPLE }),
    layer('evening-court', 0.25, 0, {
      name: 'moat/flooded-court',
      flow: { ...RIPPLE, name: 'moat/flooded-court-ripple' },
      fadeIn: AN_HOUR_LATER,
    }),
  ],
  fronts: [],
  ambient: GALLERY_AIR,
  airBlend: 160,
  ...{ cutAt: TOWER, cutGrain: true },
};
