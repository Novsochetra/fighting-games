import { missionAt } from '../data/missions/index.js';
import { keepMissionEnemies, missionEnemiesSettled } from './fighters/enemy-sheets.js';
import { heroSheetFor, keepPickedHeroes } from './fighters/hero-sheets.js';
import { keepRoadSheets, roadSheetsSettled } from './road-sheets.js';
import { backdropFor, backdropPieces, missionRoadLoaded } from './scene/backdrop.js';

const pickedHeroes = (game) =>
  game.coop?.heroId ? [game.settings.hero, game.coop.heroId] : [game.settings.hero];

// the clock holds and the loading screen stays up until the mission's road and the sheets of its own,
// its enemies' sheets and the picked Shades' strips are in, so neither a hero nor a raider shows as
// the bare body drawn for fighters without a sprite; a Shade picked to go on as loads then
export function sceneLoaded(view, game) {
  const picked = pickedHeroes(game);
  keepPickedHeroes(view, picked);
  const enemies = missionEnemiesSettled(view.enemySheets, game.missionIndex);
  const roadSheets = roadSheetsSettled(view, game.missionIndex);

  return (
    missionRoadLoaded(view, game.missionIndex) &&
    enemies &&
    roadSheets &&
    picked.every((id) => heroSheetFor(view, id).settled)
  );
}

// the share of those files that has settled, each road layer, sheet and strip counting once
export function sceneProgress(view, game) {
  const pieces = backdropPieces(backdropFor(view, missionAt(game.missionIndex).theme));
  const settledPieces = pieces.filter((piece) => piece.settled).length;

  const sheet = heroSheetFor(view, game.settings.hero);
  const strips = Object.keys(sheet.images).length;
  const settledStrips = strips - sheet.waiting;

  const enemySheets = view.enemySheets;
  keepMissionEnemies(enemySheets, game.missionIndex);
  const settledEnemies = enemySheets.needed.filter((id) => enemySheets.settled[id]).length;

  const roadSheets = keepRoadSheets(view, game.missionIndex).needed;
  const settledRoadSheets = roadSheets.filter(([sheets, name]) => sheets.settled[name]).length;

  const settled = settledPieces + settledStrips + settledEnemies + settledRoadSheets;

  return settled / (pieces.length + strips + enemySheets.needed.length + roadSheets.length);
}

// what the loading screen shows during play: the share in while the scene waits, else null; on
// the title or a menu the canvas waits unseen behind them
export function missionWait(view, game) {
  return game.mode === 'play' && !sceneLoaded(view, game) ? sceneProgress(view, game) : null;
}
