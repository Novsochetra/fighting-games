import { PAINTED_THEMES } from '../../art/painted-themes/index.js';
import { VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { courtLight } from '../../sim/stage/lamps.js';

function duskOf(backdrop, mission, zone) {
  const [name, alpha] = backdrop?.zoneScenes?.byName?.[zone?.scene]?.grade?.courtDusk ?? [];

  return name ? { alpha, color: PAINTED_THEMES[mission.theme].grade[name] } : null;
}

// a court goes a step darker as its lamps go out (`courtDusk` in its scene's `grade`: a colour and how
// much of it), behind everyone who fights there, so who has a light of their own stands out
export function drawCourtDusk({ context }, { game, backdrop, mission, cameraX }) {
  const zone = mission?.zones?.[game.stage?.zoneIndex];
  const dusk = duskOf(backdrop, mission, zone);
  const share = dusk ? 1 - courtLight(game, zone) : 0;
  if (share <= 0) {
    return;
  }

  context.save();
  context.globalCompositeOperation = 'multiply';
  context.globalAlpha = dusk.alpha * share;
  context.fillStyle = dusk.color;
  context.fillRect(cameraX, 0, VIEW_WIDTH, VIEW_HEIGHT);
  context.restore();
}
