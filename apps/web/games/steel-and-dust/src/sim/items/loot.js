import { LOOT_BLINK, LOOT_LIFETIME, LOOT_MOTION as MOTION } from '../../data/loot.js';
import { hurtBox } from '../combat/boxes.js';
import { carryPiece } from './loot-carry.js';
import { collectPiece } from './loot-collect.js';
import { updateChests } from './loot-chest.js';
import { updateLootFx } from './loot-fx.js';
import { fallAndBounce } from './loot-motion.js';
import { heroesOf } from '../coop/heroes.js';

// a piece's y is its foot, so its box stands on it
function touches(body, piece) {
  const half = MOTION.pieceWidth / 2;

  return (
    piece.x + half > body.x &&
    piece.x - half < body.x + body.width &&
    piece.y > body.y &&
    piece.y - MOTION.pieceHeight < body.y + body.height
  );
}

// the hero takes a piece only by touching it, never from afar: a jump clear over one leaves it
function isTaken(body, piece) {
  return Boolean(body) && piece.time >= MOTION.pickupDelay && touches(body, piece);
}

function bounceAbout(game, piece) {
  if (fallAndBounce(piece, game) && piece.kind !== 'apple' && !piece.clinked) {
    piece.clinked = true;
    game.io.sfx('clink', false, { x: piece.x, vol: piece.kind === 'gem' ? 0.9 : 0.6 });
  }
}

// in a run for two the piece goes to whichever hero touches it first, the player before the partner
function updatePiece(game, piece, takers) {
  if (piece.carrier) {
    carryPiece(piece);
    return;
  }

  piece.time++;
  bounceAbout(game, piece);
  const taker = takers.find(({ body }) => isTaken(body, piece));
  if (taker) {
    collectPiece(game, piece, taker.hero);
  }
}

export function isExpired(piece) {
  return piece.time >= LOOT_LIFETIME;
}

// every piece blinks through the last two seconds of its life
export function isBlinking(piece) {
  return piece.time >= LOOT_LIFETIME - LOOT_BLINK;
}

function countDown(game) {
  if (game.coinStreak.timer > 0) {
    game.coinStreak.timer--;
  }

  if (game.purseBump > 0) {
    game.purseBump--;
  }
}

export function updateLoot(game) {
  updateChests(game);
  // a knocked-out hero has no body to take anything with
  const takers = heroesOf(game).map((hero) => ({ hero, body: hurtBox(hero) }));
  for (const piece of game.loot) {
    updatePiece(game, piece, takers);
  }

  game.loot = game.loot.filter((piece) => !piece.taken && !isExpired(piece));
  updateLootFx(game);
  countDown(game);
}
