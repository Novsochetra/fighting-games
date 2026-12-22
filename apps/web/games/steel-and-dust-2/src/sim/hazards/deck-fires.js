import { CAMPFIRE, CAMPFIRE_SINGE } from '../../data/campfires.js';
import { DECK_FIRE } from '../../data/lake-hazards.js';
import { applyHit } from '../combat/apply-hit.js';
import { hurtBox, overlaps } from '../combat/boxes.js';
import { igniteTarget } from '../summons/burn.js';
import { hazardAttacker } from './hazard-attacker.js';

export function deckFireBox(fire) {
  const x = fire.deck.x + fire.dx;

  return {
    x: x - DECK_FIRE.halfWidth,
    y: fire.deck.y - DECK_FIRE.height,
    width: DECK_FIRE.halfWidth * 2,
    height: DECK_FIRE.height,
  };
}

function burn(game, fire, fighter) {
  if (fighter.side !== 'player') {
    igniteTarget(game, fighter, CAMPFIRE.burn);
    return;
  }

  if (fire.singe > 0) {
    return;
  }

  const attacker = hazardAttacker(
    { x: fire.deck.x + fire.dx, direction: 1, side: 'enemy' },
    'none',
  );
  applyHit(game, {
    attacker,
    target: fighter,
    move: CAMPFIRE_SINGE,
    x: fighter.x,
    y: fighter.y - 12,
  });
  fire.singe = CAMPFIRE.singeEvery;
}

export function updateDeckFires(game) {
  for (const fire of game.lakeRaid.fires) {
    fire.singe = Math.max(0, (fire.singe ?? 0) - 1);
    const box = deckFireBox(fire);
    for (const fighter of game.fighters.slice()) {
      const body = hurtBox(fighter);
      if (body && !fighter.entering && overlaps(box, body)) {
        burn(game, fire, fighter);
      }
    }
  }
}
