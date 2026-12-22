import { VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { currentZone, missionOf } from '../../sim/stage/mission.js';
import { ultimateDim } from './boss-ultimate.js';

// the road is nearer than the sky behind it, so it goes half as dark
const SHARE = 0.5;

function duskOf(game, view) {
  const zone = currentZone(game);
  const scenes = view.backdrops[missionOf(game).theme]?.zoneScenes;
  const picture = scenes?.fx?.[scenes.byName[zone?.scene]?.roadDusk];

  return picture?.ready ? { image: picture.image, left: zone.left } : null;
}

// the world dims for one who wades before the road is drawn, as he stands behind it; what of the road
// stands clear of the water (`roadDusk`: a picture of that alone, in the dim's own colour, twice the
// scene's pixels) takes its part of it after, under everyone who fights there
export function drawRoadDusk(painter, { game, view, fighter }) {
  const dim = ultimateDim(fighter);
  const dusk = dim > 0 ? duskOf(game, view) : null;
  if (!dusk) {
    return;
  }

  const height = Math.min(VIEW_HEIGHT, dusk.image.height / 2);
  painter.alpha(dim * SHARE);
  painter.context.drawImage(dusk.image, dusk.left, 0, VIEW_WIDTH, height);
  painter.alpha(1);
}
