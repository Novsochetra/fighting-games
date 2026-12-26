import { drawnAt } from '../../sim/bosses/false-naga-seat.js';
import { drawFalseNagaChest } from '../fx/false-naga-chest.js';
import { drawDronesBehind } from '../fx/false-naga-drone.js';
import { drawBackBursts, drawPavingBursts, drawPoolBursts } from '../fx/summons.js';
import { isBossUltimate } from './boss-ultimate.js';
import { drawFighter } from './draw-fighter.js';
import { breathOf, trembleOf } from './false-naga-breath.js';
import { drawColumnsBehind, drawDusk } from './false-naga-overload.js';
import { drawFoamBefore, drawFoamBehind, drawRunOff } from './false-naga-foam.js';
import { drawDeepShape } from './false-naga-deep.js';
import { drawInMirror } from './false-naga-mirror.js';
import { clipOverLake, clipOverStones, isInOpen } from './false-naga-over-lake.js';
import { drawHush } from './false-naga-rest.js';
import { drawLeapShadow } from './false-naga-shadow.js';
import { drawThroughArch } from './false-naga-under-arch.js';
import { drawSwell } from './false-naga-swell.js';
import { drawUnderWater } from './false-naga-under-water.js';
import { clipToPools } from './false-naga-waters.js';
import { drawWindUp } from './false-naga-wind-up.js';
import { enemyTintOf } from './zone-tint.js';

// so far down nothing is left of it over the water, whichever way it went
const UNDER = 96;

const isSeen = ({ pool, yielding }) =>
  Boolean(pool) && !pool.swim && pool.sunk < UNDER && yielding?.phase !== 'rest';

function seated(fighter, tick) {
  const { x, y, facing } = drawnAt(fighter);

  return {
    ...fighter,
    x: Math.round(x) + trembleOf(fighter, tick),
    y: Math.round(y) + breathOf(fighter, tick),
    facing,
  };
}

function drawIt(painter, { game, view, fighter }) {
  drawFighter(painter, {
    fighter,
    sheet: null,
    enemySheets: view.enemySheets,
    tickCount: game.tickCount,
    floor: fighter.y,
    zoneTint: enemyTintOf(game, view, fighter),
  });
}

// what of it is over the paving, drawn once more over the dusk
function drawOverStones(painter, scene) {
  const { game } = scene;
  if (isSeen(scene.fighter)) {
    const fighter = seated(scene.fighter, game.tickCount);
    clipOverStones(painter, game, fighter, () => drawIt(painter, { ...scene, fighter }));
  }
}

function drawBehindPaving(painter, scene) {
  const { game } = scene;
  const fighter = seated(scene.fighter, game.tickCount);
  drawFoamBehind(painter, scene);
  clipOverLake(painter, game, fighter, () => drawIt(painter, { ...scene, fighter }));
  if (!isInOpen(game, fighter)) {
    drawThroughArch(painter, { ...scene, fighter });
  }

  drawRunOff(painter, { game, fighter, y: fighter.y });
}

// it stands in the pools behind the paving, which is drawn over it, and the clear water over both
export function drawFalseNaga(painter, scene) {
  const { game, view, fighter } = scene;
  drawHush(painter, scene);
  drawColumnsBehind(painter, scene);
  drawDronesBehind(painter, scene);
  drawBackBursts(painter, game.summons, view.fxSheets);
  if (isSeen(fighter)) {
    drawBehindPaving(painter, scene);
  }

  game.projectiles
    .filter(({ kind }) => kind === 'falseNagaChest')
    .forEach((chest) => drawFalseNagaChest(painter, chest, view));
  drawSwell(painter, scene);
  drawPavingBursts(painter, game.summons, view.fxSheets);
}

function drawInWater(painter, scene) {
  const fighter = seated(scene.fighter, scene.game.tickCount);
  drawUnderWater(painter, { ...scene, fighter });
  drawInMirror(painter, { ...scene, fighter });
  drawFoamBefore(painter, scene);
}

export function drawFalseNagaMark(painter, scene) {
  const { game, fighter } = scene;
  if (isBossUltimate(fighter)) {
    drawDusk(painter, { ...scene, cameraX: Math.round(game.camera.x) }, () =>
      drawOverStones(painter, scene),
    );
  }

  if (fighter.pool?.leap && fighter.state === 'attack') {
    drawLeapShadow(painter, game, fighter);
  }

  drawWindUp(painter, scene);
  if (fighter.pool && fighter.yielding?.phase !== 'rest') {
    drawDeepShape(painter, scene);
  }

  if (isSeen(fighter)) {
    drawInWater(painter, scene);
  }

  clipToPools(painter, game, () => drawPoolBursts(painter, game.summons, scene.view.fxSheets));
}
