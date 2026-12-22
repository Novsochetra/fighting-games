import { HERO_THEMES } from '../art/hero-themes.js';
import { VIEW_HEIGHT, VIEW_WIDTH } from '../config.js';
import { heroById } from '../data/heroes.js';
import { heroIdOf, ultCaster } from '../sim/coop/heroes.js';
import { floorBelow } from '../sim/stage/terrain.js';
import { dimForBossUltimate, isBossUltimate } from './fighters/boss-ultimate.js';
import { drawInDoorway, drawWallOverHero } from './fighters/doorway.js';
import { drawFighter } from './fighters/draw-fighter.js';
import { heroSheetFor } from './fighters/hero-sheets.js';
import { drawRoadDusk } from './fighters/road-dusk.js';
import { drawSinking } from './fighters/sinking.js';
import { drawSurfacing } from './fighters/surfacing.js';
import { drawTrail } from './fighters/trail.js';
import { drawWaderMark } from './fighters/wader-mark.js';
import { wades } from './fighters/wading.js';
import { enemyTintOf } from './fighters/zone-tint.js';
import { drawCarvings } from './fx/carvings.js';
import { drawEchoes } from './fx/echoes.js';
import { drawSoldiers } from './fx/soldiers.js';
import { drawBehindBursts } from './fx/summons.js';
import { drawGroundLoot } from './scene/loot.js';
import { drawChests } from './scene/loot-chest.js';

// knocked-out fighters go behind the living, and the hero goes in front of the raiders
function drawOrder(fighters) {
  return fighters
    .slice()
    .sort(
      (first, second) =>
        (first.state === 'ko' ? 0 : 1) - (second.state === 'ko' ? 0 : 1) ||
        (first.side === 'player' ? 1 : 0) - (second.side === 'player' ? 1 : 0),
    );
}

// the world dims around the hero during the ultimate, in the Shade's own night color
function dimForUltimate(painter, game, { caster, cameraX }) {
  const { dim } = HERO_THEMES[heroById(heroIdOf(game, caster)).id].ult;
  painter
    .alpha(game.ultFreeze > 0 ? 0.6 : 0.4)
    .use(dim)
    .rect(cameraX - 8, -8, VIEW_WIDTH + 16, VIEW_HEIGHT + 16);
  painter.alpha(1);
}

// relief soldiers, carvings, the hero's echoes and the bursts rising behind him
function drawBehindFighters(painter, { game, view }) {
  drawSoldiers(painter, { summons: game.summons, view });
  drawCarvings(painter, { summons: game.summons, view });
  drawEchoes(painter, { summons: game.summons, view });
  drawBehindBursts(painter, game.summons, view.fxSheets);
}

// each hero is drawn from their own Shade's strips; a raider's sheet comes from enemySheets
function drawOne(painter, { game, view, fighter, cameraX }) {
  if (wades(fighter)) {
    drawRoadDusk(painter, { game, view, fighter });
    drawWaderMark(painter, { game, fighter });

    return;
  }

  if (isBossUltimate(fighter)) {
    dimForBossUltimate(painter, fighter, cameraX);
  }

  const sheet = heroSheetFor(view, heroIdOf(game, fighter.side === 'player' ? fighter : null));
  drawInDoorway(painter, { game, fighter }, () => {
    drawSinking(painter, fighter, () =>
      drawSurfacing(painter, fighter, () =>
        drawFighter(painter, {
          fighter,
          sheet,
          enemySheets: view.enemySheets,
          tickCount: game.tickCount,
          floor: floorBelow(game.terrain, fighter.x, fighter.y),
          zoneTint: fighter.side === 'player' ? null : enemyTintOf(game, view, fighter),
        }),
      ),
    );
    drawTrail(painter, { fighter, sheet });
  });
}

// loot lies on the road over the fallen but under everyone still standing
function drawLootOnRoad(painter, { game, view, cameraX }) {
  drawChests(painter, { game, sheets: view.lootSheets });
  drawGroundLoot(painter, { game, sheets: view.lootSheets, cameraX });
}

// what stands behind the fighters stands there, but in the ultimate it stands in the hero's light,
// over the dimmed world
export function drawFighters(painter, { game, view, cameraX }) {
  const caster = ultCaster(game) ?? game.player;
  const ultimate = game.ultFreeze > 0 || caster.state === 'ult';
  if (!ultimate) {
    drawBehindFighters(painter, { game, view });
  }

  let lootDrawn = false;
  for (const fighter of drawOrder(game.fighters)) {
    if (!lootDrawn && fighter.state !== 'ko') {
      drawLootOnRoad(painter, { game, view, cameraX });
      lootDrawn = true;
    }

    if (fighter === caster && ultimate) {
      dimForUltimate(painter, game, { caster, cameraX });
      drawBehindFighters(painter, { game, view });
    }

    drawOne(painter, { game, view, fighter, cameraX });
  }

  if (!lootDrawn) {
    drawLootOnRoad(painter, { game, view, cameraX });
  }

  drawWallOverHero(painter, { game, sheets: view.propSheets });
}

// the hero always stands in front of the raiders, so he is drawn again over a cover laid over one
export function drawHeroesOver(painter, { game, view, cameraX }) {
  for (const fighter of game.fighters.filter((each) => each.side === 'player')) {
    drawOne(painter, { game, view, fighter, cameraX });
  }
}
