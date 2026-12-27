import { LAKE_PROP_SETS } from '../../data/lake-prop-sets.js';
import { missionOf } from '../../sim/stage/mission.js';
import { drawCampfires } from './campfires.js';
import { drawConveyors } from './conveyors.js';
import { drawDerrickShadows, drawDerricks } from './derricks.js';
import { drawHammerMarks, drawHammers } from './hammers.js';
import { drawHornets } from './hornets.js';
import { drawKegs } from './kegs.js';
import { drawLampSmoke } from './lamp-smoke.js';
import { drawNests } from './nests.js';
import { drawQuicksand } from './quicksand.js';
import { drawSlabs } from './slabs.js';
import { drawSpikeTraps, drawSpikesOver } from './spike-traps.js';
import { drawTempleBoulders } from './temple-boulders.js';
import { drawFallingTopples, drawTopples } from './topples.js';
import { drawTowerStones, drawTowers } from './towers.js';
import { drawVents } from './vents.js';

// a road's set of props may have a keg of its own (`keg`, a sheet of FX_SPRITES)
const kegOf = (game) => LAKE_PROP_SETS[missionOf(game).lakeProps]?.keg;

// the road's own pictures, those its backdrop names in `fx`
const spritesOf = (view, game) => view.backdrops?.[missionOf(game).theme]?.zoneScenes?.fx ?? null;

// what lies or stands on the road in front of the crates and behind the fighters, with the marks
// on the floor where something is about to come down
export function drawRoadProps(painter, { game, view, backdrop, cameraX }) {
  const sheets = view.fxSheets;
  const tick = game.tickCount;

  drawConveyors(painter, sheets, { conveyors: game.conveyors, cameraX, tick });
  drawKegs(painter, sheets, { kegs: game.kegs, cameraX, tick, name: kegOf(game) });
  drawCampfires(painter, sheets, { campfires: game.campfires, cameraX, tick });
  drawHammerMarks(painter, { hammers: game.hammers, cameraX, tick });
  drawSpikeTraps(painter, sheets, { spikeTraps: game.spikeTraps, cameraX });
  drawQuicksand(painter, sheets, { quicksand: game.quicksand, cameraX, tick });
  drawVents(painter, sheets, { vents: game.vents, cameraX });
  const sprites = spritesOf(view, game);
  drawSlabs(painter, sheets, { slabs: game.slabs, cameraX, tick, sprites });
  drawTowers(painter, sheets, { towers: game.towers, cameraX, tick });
  drawNests(painter, sheets, { nests: game.nests, cameraX });
  // the block swings behind the fighters, or it would hide whoever stands there
  drawDerrickShadows(painter, { game, cameraX });
  drawDerricks(painter, { game, sprites, cameraX });
  drawLampSmoke(painter, { lamps: game.lamps, sprites, cameraX });
  drawTopples(painter, { game, topples: backdrop?.topples, cameraX });
}

// what hangs, rolls, falls or flies over the fighters
export function drawOverheadProps(painter, { game, view, backdrop, cameraX }) {
  drawSpikesOver(painter, view.fxSheets, { spikeTraps: game.spikeTraps, cameraX });
  drawHammers(painter, view.fxSheets, { hammers: game.hammers, cameraX });
  drawTempleBoulders(painter, view.fxSheets, { game, cameraX });
  drawTowerStones(painter, view.fxSheets, { towers: game.towers, cameraX });
  drawHornets(painter, view.fxSheets, { nests: game.nests, cameraX, tick: game.tickCount });
  drawFallingTopples(painter, { game, topples: backdrop?.topples, cameraX });
}
