import { shareOver } from '../../../lib/math.js';
import { drawPlate } from '../plate-picture.js';
import { zoneShare } from '../zone-plates.js';
import { drawHorizon } from './draw-horizon.js';
import { eclipseColors } from './eclipse-colors.js';
import { drawStars } from './draw-stars.js';
import { drawStreaks } from './draw-streaks.js';
import { drawSun } from './draw-sun.js';
import { sunPhase } from './sun-phase.js';

function drawZoneStreaks(context, { mission, backdrop, cameraX }, look) {
  mission.zones.forEach((zone, index) => {
    const { streaks } = backdrop.eclipse.zones[zone.scene] ?? {};
    const alpha = streaks ? zoneShare(mission, index, cameraX) : 0;
    if (alpha > 0) {
      drawStreaks(context, streaks, { ...look, alpha });
    }
  });
}

// the sky a road began under comes back with the sun (`newDay`, the zone it is taken from): over the dark plate of
// the last zone, its own clouds with it
function drawNewDay(context, { backdrop, cameraX }, look) {
  const { from, to, scene } = backdrop.eclipse.newDay;
  const alpha = shareOver([from, to], look.phase);
  const plate = backdrop.zoneScenes.byName[scene]?.plate;
  drawPlate(context, plate, { span: { from: cameraX }, cameraX, alpha });

  return alpha;
}

// over a zone's plate and behind all its layers, still on the screen whatever the camera does
export function drawEclipseSky(painter, setLayer, scene) {
  const { eclipse } = scene.backdrop;
  if (!eclipse) {
    return;
  }

  setLayer(0, false);

  const { context } = painter;
  const { game } = scene;
  const colors = eclipseColors(scene.mission);
  const phase = sunPhase(scene);
  const look = { tick: game.tickCount, phase, colors };

  const newDay = drawNewDay(context, scene, look);
  drawHorizon(context, eclipse, look);
  drawStars(context, eclipse.stars, look);
  drawSun(context, eclipse, { game, phase, colors });
  drawZoneStreaks(context, scene, look);
  if (newDay > 0) {
    drawStreaks(context, eclipse.zones[eclipse.newDay.scene].streaks, { ...look, alpha: newDay });
  }
}
