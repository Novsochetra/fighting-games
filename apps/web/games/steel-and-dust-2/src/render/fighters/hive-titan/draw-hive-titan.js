import { dimForBossUltimate, isBossUltimate } from '../boss-ultimate.js';
import { drawBreath } from './draw-breath.js';
import { drawFace } from './draw-face.js';
import { drawHands } from './draw-hands.js';
import { drawGivenSun, drawSound, drawSwallowed } from './draw-light.js';
import { drawGongs } from './draw-place.js';
import { drawRings } from './draw-rings.js';
import { drawSigns } from './draw-signs.js';
import { drawWreck } from './draw-wreck.js';
import { groundAt } from '../../../sim/stage/terrain.js';
import { VIEW_WIDTH } from '../../../config.js';

export const isHiveTitan = (fighter) => Boolean(fighter.def?.apart);

const isOnScreen = ({ left, right, faceHome }, cameraX) =>
  Boolean(faceHome) && right > cameraX && left < cameraX + VIEW_WIDTH;

function drawPlace(painter, { game, view, mission, cameraX, boss }) {
  const zone = mission.zones.find((each) => isOnScreen(each, cameraX));
  if (!zone) {
    return;
  }

  const { gongs, x } = zone.faceHome;
  const floor = groundAt(game.terrain, x);
  drawGongs(painter, { sheets: view.fxSheets, places: gongs, duel: boss?.duel, floor });
}

// he floats behind the terrace, so its floor hides what of him is lower; only while the rings of his ultimate
// close is he before it, over the darkened world
export function drawHiveTitanBehind(painter, scene) {
  const { game, view, cameraX } = scene;
  const boss = game.fighters.find((fighter) => isHiveTitan(fighter) && fighter.duel);
  drawPlace(painter, { ...scene, boss });
  if (!boss) {
    return;
  }

  if (!isBossUltimate(boss)) {
    drawFace(painter, { view, boss });
  }

  drawGivenSun(painter, { boss, sheets: view.fxSheets, cameraX });
}

// his claws, and the signs of what they are about to do, lie over the floor
export function drawHiveTitanOver(painter, { view, boss, cameraX }) {
  const { duel } = boss;
  if (!duel) {
    return;
  }

  if (isBossUltimate(boss)) {
    dimForBossUltimate(painter, boss, cameraX);
    drawFace(painter, { view, boss });
    drawSwallowed(painter, { duel, sheets: view.fxSheets, cameraX });
  }

  drawSigns(painter, duel);
  drawBreath(painter, duel);
  drawHands(painter, { view, boss });
  drawWreck(painter, duel, view.fxSheets);
  drawRings(painter, duel);
  drawSound(painter, boss);
}
