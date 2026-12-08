import { VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { drawAmbient } from './ambient/index.js';
import { sceneSpan } from './zone-scenes.js';
import { isFightOver } from '../../sim/stage/loot-time.js';

// a zone's own air (`ambient` in its scene) moves only over its own stretch of road, laid out from
// its left wall, so a shaft set at an offset lands on that spot of the zone
export function drawSceneAir(painter, { scene, colors, plane }) {
  const { mission, backdrop, cameraX, game } = scene;
  const byName = backdrop.zoneScenes?.byName;
  if (!byName) {
    return;
  }

  mission.zones.forEach((zone, index) => {
    const own = byName[zone.scene];
    // once the zone's boss is down, its air may come more alive (`afterBoss`)
    const after = zone.boss && isFightOver(game) ? (own?.afterBoss ?? []) : [];
    const effects = own?.ambient && [...own.ambient, ...after];
    const span = sceneSpan(mission, index);
    if (!effects || span.to <= cameraX || span.from >= cameraX + VIEW_WIDTH) {
      return;
    }

    const { context } = painter;
    context.save();
    context.beginPath();
    context.rect(span.from - cameraX, 0, span.to - span.from, VIEW_HEIGHT);
    context.clip();

    const tick = game.tickCount;
    drawAmbient(painter, { effects, plane, tick, cameraX: cameraX - zone.left, colors });
    context.restore();
  });
}
