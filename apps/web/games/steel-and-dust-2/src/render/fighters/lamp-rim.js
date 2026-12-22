import { FX_COLORS } from '../../art/fx-colors.js';
import { BOAT_KINDS } from '../../data/boats.js';
import { ENEMY_SPRITES } from '../../data/enemies/enemy-sprites.js';
import { WEAPONS } from '../../data/weapons/index.js';
import { clamp } from '../../lib/math.js';
import { heroIdOf } from '../../sim/coop/heroes.js';
import { enemyAnimation } from '../../sim/enemy-animation.js';
import { heroAnimation } from '../../sim/hero-animation.js';
import { duskShare } from '../scene/boat-dusk.js';
import { isBlinkedOut } from './draw-fighter.js';
import { enemySheetReady } from './enemy-sheets.js';
import { drawEnemyFrame, spriteSize } from './enemy-sprites.js';
import { drawHeroFrame } from './hero-sprites.js';
import { heroSheetFor } from './hero-sheets.js';

// how far a boat's lamp tells on whoever stands by it, and how high over his feet it takes him
const REACH = 58;
const CHEST = 24;
const ALPHA = 0.85;

// a boat that has gone into the storm lights her fighters by her lamp alone
export function lampsAlight(boats = []) {
  return boats.flatMap((boat) => {
    const { lights = [], deckLeft, topY } = BOAT_KINDS[boat.kind];
    const share = duskShare(boat);

    return share > 0
      ? lights.map(([x, y]) => ({ x: boat.x - deckLeft + x, y: boat.y - topY + y, share }))
      : [];
  });
}

export function rimBy(fighter, { x, y, share }) {
  const away = Math.hypot(fighter.x - x, fighter.y - CHEST - y);

  return {
    side: Math.sign(x - fighter.x) || 1,
    alpha: ALPHA * share * clamp(1.4 - away / REACH, 0, 1),
  };
}

function drawShape(painter, { game, view, fighter, side }) {
  const at = {
    x: fighter.x + side,
    y: fighter.y,
    facing: fighter.facing,
    tint: FX_COLORS.lampRim,
  };
  if (fighter.side === 'player') {
    const frame = heroAnimation(fighter);
    const row = frame[2] ?? WEAPONS[fighter.weapon.id].spriteRow;
    drawHeroFrame(painter, heroSheetFor(view, heroIdOf(game, fighter)), { ...at, frame, row });

    return;
  }

  const id = fighter.def.sprite;
  if (enemySheetReady(view.enemySheets, id)) {
    const frame = enemyAnimation(fighter, ENEMY_SPRITES[id]);
    drawEnemyFrame(painter, view.enemySheets, { ...at, id, frame, size: spriteSize(fighter) });
  }
}

export function drawLampRims(painter, { game, view }) {
  const lamps = lampsAlight(game.boats);
  for (const lamp of lamps) {
    for (const fighter of game.fighters) {
      const { side, alpha } = rimBy(fighter, lamp);
      if (alpha > 0 && !fighter.removed && !isBlinkedOut(fighter, game.tickCount)) {
        painter.alpha(alpha);
        drawShape(painter, { game, view, fighter, side });
      }
    }
  }

  if (lamps.length) {
    painter.alpha(1);
  }
}
