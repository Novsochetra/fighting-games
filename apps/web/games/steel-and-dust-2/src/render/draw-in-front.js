import { drawDebugBoxes } from './fx/debug-boxes.js';
import { drawEffects } from './fx/effects.js';
import { drawFloaters } from './fx/floaters.js';
import { drawProjectiles } from './fx/hazards.js';
import { drawParticles } from './fx/particles.js';
import { drawShockwaves } from './fx/shockwaves.js';
import { shotSurface } from './fx/shot-surface.js';
import { drawSummons } from './fx/summons.js';
import { drawLakeRaid } from './fx/lake-raid.js';
import { drawLootSparkles } from './scene/loot.js';
import { missionOf } from '../sim/stage/mission.js';
import { groundAt } from '../sim/stage/terrain.js';
import { drawPlayerTags } from './fighters/player-tags.js';
import { isWrittenOnScreen } from './hud/loud-words.js';
import { drawHomeward } from './wall/homeward.js';

function drawTagsOf(painter, { game, riders }) {
  if (riders) {
    drawPlayerTags(painter, game);
  }
}

// a blow's sparks are where the picture is punched in and shaken: on a road of whole pixels (`solidDust`) they keep theirs
function drawSparks(painter, { game, view, cameraX, setLayer }) {
  const { solidDust } = missionOf(game);
  if (solidDust) {
    setLayer?.whole(-cameraX);
  }

  const floorAt = (x) => groundAt(game.terrain, x);
  drawParticles(painter, game.particles, { solidDust, sheets: view.fxSheets, floorAt });
  drawEffects(painter, game.effects);
  if (solidDust) {
    setLayer?.(-cameraX, true);
  }
}

export function drawInFront(painter, { game, view, riders, cameraX, setLayer }) {
  drawLakeRaid(painter, { game, sheets: view.lakeSheets });
  drawSummons(painter, game.summons, view.fxSheets);
  drawHomeward(painter, game);
  drawShockwaves(painter, game.shockwaves, view.fxSheets);

  const mission = missionOf(game);
  const backdrop = view.backdrops?.[mission.theme];
  const surfaceAt = shotSurface(game.terrain, mission);
  drawProjectiles(painter, game.projectiles, view.fxSheets, { backdrop, surfaceAt });

  drawSparks(painter, { game, view, cameraX, setLayer });
  drawLootSparkles(painter, { game, sheets: view.lootSheets });

  if (!isWrittenOnScreen(game)) {
    drawFloaters(painter, game.floaters, {
      edged: game.boss?.def.edgedText,
      all: mission.edgedWords,
    });
    drawTagsOf(painter, { game, riders });
  }

  if (game.settings.hitboxes) {
    drawDebugBoxes(painter, game);
  }
}
