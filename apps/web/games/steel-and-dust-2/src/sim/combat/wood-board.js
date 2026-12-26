import { COLORS } from '../../art/colors.js';
import { BREAKS, WEAR } from '../../data/enemies/board-wear.js';
import { clamp } from '../../lib/math.js';
import { isPlayer } from '../fighters/loadout.js';
import { addFloatText } from '../fx/effects.js';
import { dropGear } from '../fx/loose-gear.js';
import { burstMaterial } from '../fx/material-bursts.js';
import { shake } from '../fx/camera-fx.js';
import { strikePoints } from '../pose/weapon-line.js';
import { reactToHit } from './hit-reaction.js';

// the board's face, ahead of its bearer, the span of it a blade can meet, and where words clear it
const FACE = 5;
const SPAN = [4, 30];
const OVER = 44;
// how long he reels when it gives way, and how far it throws him
const GIVES_WAY = { move: { hitstun: 40 }, knockback: [2.6, 0] };

// a hero's blow is as high as the blade is drawn, a shot's where it struck
function heightOf({ attacker, y }) {
  const swings = isPlayer(attacker) && attacker.state === 'attack' && attacker.move;

  return swings ? strikePoints(attacker).tip.y : y;
}

export function boardContact({ x, y, facing, def }, hit) {
  return {
    x: x + facing * (def.boardAhead + FACE),
    y: y - clamp(y - heightOf(hit), ...SPAN),
    wordY: y - OVER,
  };
}

const chip = (game, { x, y }, direction) =>
  burstMaterial(game, { target: { def: { material: 'wood' } }, x, y }, direction);

function giveWay(game, target, at) {
  Object.assign(target, { boardHits: 0, blockFlash: 0, shieldBroke: target.animTime });
  dropGear(game, { bearer: target, direction: -target.facing, pieces: ['halfHigh', 'halfLow'] });
  target.def = target.def.bereft;
  reactToHit(game, target, { ...GIVES_WAY, direction: -target.facing });
  // the last BLOCK would stand under it
  game.floaters = game.floaters.filter(({ oneAtATime }) => !oneAtATime);
  addFloatText(game, { x: target.x, y: at.wordY, text: 'guard break!', color: COLORS.orange });
  chip(game, at, -target.facing);
  shake(game, 2, 8);
  game.io.sfx('break');
}

// every light blow it stops wears the board: it cracks, splits, and at last breaks and lets one by
export function wearBoard(game, target, at) {
  chip(game, at, target.facing);
  target.boardHits = (target.boardHits ?? 0) + 1;

  if (target.boardHits >= BREAKS) {
    giveWay(game, target, at);
  } else if (WEAR.some(({ from }) => from === target.boardHits)) {
    chip(game, at, target.facing);
    game.io.sfx('boardCrack', false, { x: at.x });
  }
}
