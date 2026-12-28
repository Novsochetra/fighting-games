import { heroIdOf } from '../sim/coop/heroes.js';
import { missionOf } from '../sim/stage/mission.js';
import { floorBelow, groundAt } from '../sim/stage/terrain.js';
import { dimForBossUltimate, isBossUltimate } from './fighters/boss-ultimate.js';
import { drawInDoorway, drawWallOverHero } from './fighters/doorway.js';
import { drawOrder } from './fighters/draw-order.js';
import { heroSheetFor } from './fighters/hero-sheets.js';
import { layDim } from './fighters/lay-dim.js';
import { drawRoadDusk } from './fighters/road-dusk.js';
import { drawPartOfPlace } from './fighters/part-of-place.js';
import { drawSinking } from './fighters/sinking.js';
import { drawSurfacing } from './fighters/surfacing.js';
import { drawTrail } from './fighters/trail.js';
import { drawWaderMark } from './fighters/wader-mark.js';
import { wades } from './fighters/wading.js';
import { castingHero, heroDim, nightOf, raiderInk } from './fighters/world-dims.js';
import { bossRimOf, enemyTintOf, heroTintOf } from './fighters/zone-tint.js';
import { drawEchoes } from './fx/echoes.js';
import { drawFireShadows } from './fx/fire-shadows.js';
import { drawLightCopies } from './fx/light-copies.js';
import { drawBehindBursts } from './fx/summons.js';
import { isInDevil } from './scene/deck-devils.js';
import { drawGroundLoot } from './scene/loot.js';
import { isDrawnInBoat } from './scene/boat-riders.js';
import { isBehindCrest } from './scene/cover-crest.js';
import { drawChests } from './scene/loot-chest.js';
import { drawInPool } from './scene/wading/feet-in-pool.js';
import { drawFighterOrLight } from './wall/homeward.js';

// the hero's copies in light, his echoes and fire shadows and the bursts rising behind him
function drawBehindFighters(painter, { game, view }) {
  drawLightCopies(painter, { summons: game.summons, view });
  drawEchoes(painter, { summons: game.summons, view });
  drawFireShadows(painter, { summons: game.summons, view });
  drawBehindBursts(painter, game.summons, view.fxSheets);
}

const looksOnRoad = ({ shadowsCut, outlinedWords, raiderFlash }, floorAt) => ({
  shadowEnds: shadowsCut ? floorAt : null,
  marks: !outlinedWords,
  litBlows: Boolean(raiderFlash?.lit),
});

// each hero is drawn from their own Shade's strips; a raider's sheet comes from enemySheets
function optionsOf({ game, view, fighter, aloft, shapeOnly, shade = 1 }) {
  const isHero = fighter.side === 'player';
  const mission = missionOf(game);
  const floorAt = (x) => floorBelow(game.terrain, x, fighter.y);

  return {
    ...{ fighter, shapeOnly, shade, floorAt, tickCount: game.tickCount },
    sheet: heroSheetFor(view, heroIdOf(game, isHero ? fighter : null)),
    fxSheets: view.fxSheets,
    enemySheets: view.enemySheets,
    floor: floorAt(fighter.x),
    ground: groundAt(game.terrain, fighter.x),
    aloft: aloft || isInDevil(game, fighter),
    ...looksOnRoad(mission, floorAt),
    ink: raiderInk(game),
    rimLight: shapeOnly ? null : bossRimOf(game, view, fighter),
    zoneTint: (isHero ? heroTintOf : enemyTintOf)(game, view, fighter),
    fx: view.backdrops?.[mission.theme]?.zoneScenes?.fx,
  };
}

function drawOne(painter, scene) {
  const { game, fighter } = scene;
  const options = optionsOf(scene);
  const { sheet, floor } = options;
  const mission = missionOf(game);
  const pool = { fighter, mission, floor, tick: game.tickCount };
  const drawStanding = () => drawInPool(painter, pool, () => drawFighterOrLight(painter, options));
  const drawRising = () => drawSurfacing(painter, fighter, drawStanding);

  drawInDoorway(painter, { game, fighter }, () => {
    drawSinking(painter, fighter, drawRising);
    drawTrail(painter, { fighter, sheet, drawnBlows: mission.drawnBlows });
  });
}

// a boss's ultimate dims the world as he is drawn in his turn, and not again as he is drawn once more
// over the dust (`drawAgain`)
export function drawOneFighter(painter, { cameraX, ...scene }) {
  const { game, view, fighter } = scene;
  if (drawPartOfPlace(painter, { game, view, fighter, cameraX })) {
    return;
  }

  if (wades(fighter)) {
    drawRoadDusk(painter, { game, view, fighter });
    drawWaderMark(painter, { game, view, fighter });

    return;
  }

  if (isBossUltimate(fighter)) {
    dimForBossUltimate(painter, fighter, cameraX);
  }

  drawOne(painter, scene);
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
export function drawFighters(painter, { game, view, cameraX, aloft, shade, lowerAt }) {
  const caster = castingHero(game);
  if (!caster) {
    drawBehindFighters(painter, { game, view });
  }

  const onRoad = game.fighters.filter(
    (fighter) => !fighter.rides && !isDrawnInBoat(game, fighter) && !isBehindCrest(game, fighter),
  );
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

    drawOnDeck(painter, { game, view, fighter, cameraX, aloft, shade, lowerAt });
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

// some of them once more, over what was laid over them; `shapeOnly`: without their shadows and the wind of their wings
export function drawAgain(painter, { game, view, shapeOnly }, fighters) {
  for (const fighter of drawOrder(fighters)) {
    drawOne(painter, { game, view, fighter, shapeOnly });
  }
}

// the hero always stands in front of the raiders, so he is drawn again over a cover laid over one
export function drawHeroesOver(painter, scene) {
  drawAgain(
    painter,
    scene,
    scene.game.fighters.filter((each) => each.side === 'player'),
  );
}
