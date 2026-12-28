import { FX_COLORS } from '../../art/fx-colors.js';
import { surfaceAt, waterBehind } from '../../data/missions/floods.js';
import { acrossFlood, isInGold } from '../../sim/bosses/yield-frames.js';
import { drawBeyondBursts } from '../fx/summons.js';
import { dimForBossUltimate, isBossUltimate } from './boss-ultimate.js';
import { drawFighter } from './draw-fighter.js';
import { drawHiveTitanBehind, isHiveTitan } from './hive-titan/draw-hive-titan.js';
import { drawFalseNaga } from './false-naga.js';
import { cutByWater, drawRingAhead, drawRingBehind } from './wade-ring.js';
import { drawFoamCollar, drawRunOff } from './water-off-him.js';
import { enemyTintOf } from './zone-tint.js';

const REACH = 200;
const TALL = 400;
// the first of his rise only stirs the water over him
const STIRS = 0.18;
// the road hides him this far under its top, where no water stands higher
const HIDDEN = 14;
const NEAR = 34;
const FAR = 22;

export const wades = (fighter) => Boolean(fighter.def?.wades);

const smooth = (share) => share * share * (3 - 2 * share);

export function wadingDrop({ surfacing, yielding, def }) {
  if (yielding) {
    return Math.round(yielding.sunk);
  }

  if (!(surfacing > 0)) {
    return 0;
  }

  const { ticks, depth } = def.surfaces;
  const share = Math.max(0, (1 - surfacing / ticks - STIRS) / (1 - STIRS));

  return Math.round(depth * (1 - smooth(share)));
}

// the row the water over the road cuts him off at, or a little under the road that hides him
export function waterlineOf(terrain, { x, y }) {
  const row = terrain.floods ? surfaceAt(terrain, x) : null;

  return Math.min(y + HIDDEN, row ?? y + HIDDEN);
}

// where he is drawn: at the causeway, sunk as far as he is, or across the flood on his pedestal
export function standOf(terrain, fighter, pedestal) {
  const across = fighter.yielding && pedestal ? acrossFlood(fighter.yielding, pedestal) : null;
  if (across) {
    return { ...across, half: FAR };
  }

  const over = waterlineOf(terrain, fighter);
  const behind = waterBehind(terrain, fighter.x);

  return {
    x: fighter.x,
    y: fighter.y + wadingDrop(fighter),
    facing: fighter.facing,
    line: Math.min(over, behind ?? over),
    // where the water at the road's back shows, his arms and club still reach out over the road
    over: behind === null ? null : over,
    half: NEAR,
  };
}

function drawCutOff(painter, stand, draw) {
  const { x, line, over } = stand;
  if (line === null) {
    draw();
    return;
  }

  const { context } = painter;
  context.save();
  context.beginPath();
  if (over) {
    cutByWater(context, stand, { reach: REACH, tall: TALL });
  } else {
    context.rect(Math.round(x) - REACH, line - TALL, REACH * 2, TALL);
  }

  context.clip();
  draw();
  context.restore();
}

// a ring of the water he stands in shows round him where it lies open at the road's back
function drawInWater(painter, { fighter, stand, tick }, draw) {
  const { line, over } = stand;
  if (over) {
    drawRingBehind(painter, { fighter, stand, tick });
  }

  drawCutOff(painter, stand, draw);
  if (line !== null) {
    drawRunOff(painter, { fighter, stand, tick });
    (over ? drawRingAhead : drawFoamCollar)(painter, { fighter, stand, tick });
  }
}

// the gold he climbs in shines past his edge
const SHINE = { color: FX_COLORS.gazeGold, alpha: 0, rim: FX_COLORS.sunWhite };

const zoneOf = (mission, x) => mission.zones.find((each) => x >= each.left && x < each.right);

function drawWader(painter, { game, view, mission, fighter, cameraX }) {
  if (isBossUltimate(fighter)) {
    dimForBossUltimate(painter, fighter, cameraX);
  }

  const { tickCount: tick } = game;
  const stand = standOf(game.terrain, fighter, zoneOf(mission, fighter.x)?.pedestal);
  const { x, y, facing } = stand;
  const inGold = Boolean(fighter.yielding) && isInGold(fighter.yielding);

  drawInWater(painter, { fighter, stand, tick }, () =>
    drawFighter(painter, {
      fighter: { ...fighter, x, y, facing },
      sheet: null,
      enemySheets: view.enemySheets,
      tickCount: tick,
      floor: fighter.y,
      zoneTint: inGold ? SHINE : enemyTintOf(game, view, fighter),
    }),
  );
}

// one who wades stands in the flood behind the road he fights beside, and is drawn under it
export function drawWaders(painter, scene) {
  drawHiveTitanBehind(painter, scene);
  for (const fighter of scene.game.fighters.filter((each) => wades(each) && !isHiveTitan(each))) {
    const draw = fighter.def.inPools ? drawFalseNaga : drawWader;
    draw(painter, { ...scene, fighter });
  }

  drawBeyondBursts(painter, scene.game.summons, scene.view.fxSheets);
}
