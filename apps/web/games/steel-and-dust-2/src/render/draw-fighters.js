import { heroIdOf } from '../sim/coop/heroes.js';
import { missionOf } from '../sim/stage/mission.js';
import { floorBelow, groundAt } from '../sim/stage/terrain.js';
import { dimForBossUltimate, isBossUltimate } from './fighters/boss-ultimate.js';
import { drawInDoorway, drawWallOverHero } from './fighters/doorway.js';
import { drawFighter } from './fighters/draw-fighter.js';
import { drawOrder } from './fighters/draw-order.js';
import { heroSheetFor } from './fighters/hero-sheets.js';
import { layDim } from './fighters/lay-dim.js';
import { drawRoadDusk } from './fighters/road-dusk.js';
import { drawSinking } from './fighters/sinking.js';
import { drawSurfacing } from './fighters/surfacing.js';
import { drawTrail } from './fighters/trail.js';
import { drawWaderMark } from './fighters/wader-mark.js';
import { wades } from './fighters/wading.js';
import { castingHero, heroDim, nightOf, raiderInk } from './fighters/world-dims.js';
import { enemyTintOf, heroTintOf } from './fighters/zone-tint.js';
import { drawCarvings } from './fx/carvings.js';
import { drawEchoes } from './fx/echoes.js';
import { drawFireShadows } from './fx/fire-shadows.js';
import { drawSoldiers } from './fx/soldiers.js';
import { drawBehindBursts } from './fx/summons.js';
import { drawGroundLoot } from './scene/loot.js';
import { isDrawnInBoat } from './scene/boat-riders.js';
import { drawChests } from './scene/loot-chest.js';

// relief soldiers, carvings, the hero's echoes and fire shadows and the bursts rising behind him
function drawBehindFighters(painter, { game, view }) {
  drawSoldiers(painter, { summons: game.summons, view });
  drawCarvings(painter, { summons: game.summons, view });
  drawEchoes(painter, { summons: game.summons, view });
  drawFireShadows(painter, { summons: game.summons, view });
  drawBehindBursts(painter, game.summons, view.fxSheets);
}

// each hero is drawn from their own Shade's strips; a raider's sheet comes from enemySheets
export function drawOneFighter(painter, { game, view, fighter, cameraX, shade = 1 }) {
  if (wades(fighter)) {
    drawRoadDusk(painter, { game, view, fighter });
    drawWaderMark(painter, { game, view, fighter });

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
          fxSheets: view.fxSheets,
          enemySheets: view.enemySheets,
          tickCount: game.tickCount,
          floor: floorBelow(game.terrain, fighter.x, fighter.y),
          shade,
          ground: groundAt(game.terrain, fighter.x),
          ink: raiderInk(game),
          zoneTint: (fighter.side === 'player' ? heroTintOf : enemyTintOf)(game, view, fighter),
          fx: view.backdrops?.[missionOf(game).theme]?.zoneScenes?.fx,
        }),
      ),
    );
    drawTrail(painter, { fighter, sheet });
  });
}

// on a deck that tips (`lowerAt`: how many rows it is down at a column) whoever stands on it goes with it
function drawOnDeck(painter, { lowerAt, ...scene }) {
  const { fighter } = scene;
  const lower = lowerAt && !fighter.airborne ? lowerAt(fighter.x) : 0;
  if (!lower) {
    drawOneFighter(painter, scene);

    return;
  }

  painter.context.save();
  painter.context.translate(0, lower);
  drawOneFighter(painter, scene);
  painter.context.restore();
}

// loot lies on the road over the fallen but under everyone still standing
export function drawLootOnRoad(painter, { game, view, cameraX }) {
  drawChests(painter, { game, sheets: view.lootSheets });
  drawGroundLoot(painter, { game, sheets: view.lootSheets, cameraX });
}

// what stands behind the fighters stands there, but in the ultimate it stands in the hero's light,
// over the dimmed world. An ultimate with its own night lays it behind every fighter, the fallen too,
// and over the loot, which would shine on in the black
export function drawFighters(painter, { game, view, cameraX, shade, lowerAt }) {
  const caster = castingHero(game);
  if (!caster) {
    drawBehindFighters(painter, { game, view });
  }

  const onRoad = game.fighters.filter((fighter) => !fighter.rides && !isDrawnInBoat(game, fighter));
  const order = drawOrder(onRoad);
  const hasNight = Boolean(caster && nightOf(game, caster));
  const litFrom = hasNight ? order[0] : caster;
  const lootUnder = hasNight ? order[0] : order.find(({ state }) => state !== 'ko');

  for (const fighter of order) {
    if (fighter === lootUnder) {
      drawLootOnRoad(painter, { game, view, cameraX });
    }

    if (fighter === litFrom) {
      layDim(painter, heroDim(game, caster), cameraX);
      drawBehindFighters(painter, { game, view });
    }

    drawOnDeck(painter, { game, view, fighter, cameraX, shade, lowerAt });
  }

  if (!lootUnder) {
    drawLootOnRoad(painter, { game, view, cameraX });
  }

  drawWallOverHero(painter, { game, sheets: view.propSheets });
}

// raiders still on a raft of their own at a gallop are drawn with it, behind all that stands on the
// heroes' deck (scene/boat-lanes.js), each swaying a little as it goes
export function drawRiders(painter, { game, view, cameraX }) {
  for (const fighter of game.fighters.filter(({ rides }) => rides)) {
    painter.context.save();
    painter.context.translate(fighter.sways, 0);
    drawOneFighter(painter, { game, view, fighter, cameraX });
    painter.context.restore();
  }
}

// the hero always stands in front of the raiders, so he is drawn again over a cover laid over one
export function drawHeroesOver(painter, { game, view, cameraX }) {
  for (const fighter of game.fighters.filter((each) => each.side === 'player')) {
    drawOneFighter(painter, { game, view, fighter, cameraX });
  }
}
