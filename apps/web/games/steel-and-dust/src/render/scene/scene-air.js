import { VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { drawAmbient } from './ambient/index.js';
import { sceneSpan } from './zone-scenes.js';
import { BOSS_KITS } from '../../data/enemies/boss-kits/index.js';
import { isFightOver } from '../../sim/stage/loot-time.js';

function bossTurned(game) {
  const { boss } = game;
  const below = boss && BOSS_KITS[boss.kind]?.phaseTwo?.below;

  return Boolean(below) && boss.state !== 'ko' && boss.hp / boss.maxHp <= below;
}

// the air a zone adds as its boss turns (`phaseTwo`, the storm breaking) and once he is down
// (`afterBoss`)
function laterAir(game, zone, own) {
  if (!zone.boss) {
    return [];
  }

  const after = isFightOver(game) ? (own?.afterBoss ?? []) : [];
  const turned = bossTurned(game) ? (own?.phaseTwo ?? []) : [];

  return [...turned, ...after];
}

export function zonesHaveAir(backdrop, plane) {
  const scenes = Object.values(backdrop?.zoneScenes?.byName ?? {});
  const effects = scenes.flatMap((own) => [
    ...(own.ambient ?? []),
    ...(own.phaseTwo ?? []),
    ...(own.afterBoss ?? []),
  ]);

  return effects.some((effect) => effect.plane === plane);
}

// on a ride under open sky the zone left's sky stays still while its ground sinks away, so what
// belongs to its ground (a fire basket's flames, `ride: false`) is not left burning in the air
export const airOnRide = (effects, riding) =>
  riding ? effects.filter((effect) => effect.ride !== false) : effects;

// a zone's own air (`ambient` in its scene) moves only over its own stretch of road, laid out from
// its left wall, so a shaft set at an offset lands on that spot of the zone
export function drawSceneAir(painter, { scene, colors, plane }) {
  const { mission, backdrop, cameraX, game, riding = false } = scene;
  const byName = backdrop.zoneScenes?.byName;
  if (!byName) {
    return;
  }

  mission.zones.forEach((zone, index) => {
    const own = byName[zone.scene];
    const effects =
      own?.ambient && airOnRide([...own.ambient, ...laterAir(game, zone, own)], riding);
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
    const sprites = backdrop.zoneScenes.fx;
    const air = { effects, plane, tick, cameraX: cameraX - zone.left, colors, game, sprites };
    drawAmbient(painter, air);
    context.restore();
  });
}
