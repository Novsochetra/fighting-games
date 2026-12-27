import { COLORS } from '../../art/colors.js';
import { MOAT } from '../../data/moat.js';
import { knockOut } from '../combat/knock-out.js';
import { endMove } from '../fighters/actions.js';
import { addFloatText } from '../fx/effects.js';

// the hero or a boss hauls out onto the shore, and only the hero pays for the fall what the water
// `costs`, unless he was all but ashore (`unhurt`); a knocked-out body is laid there and stays down
export function climbOut(game, fighter, { x, y, unhurt = false, costs = MOAT.heroDamage }) {
  Object.assign(fighter, { x, y, vx: 0, vy: 0, airborne: false, airDashUsed: false, pogoCount: 0 });
  if (fighter.state === 'ko') {
    return;
  }

  endMove(game, fighter);
  if (fighter.side === 'player' && !unhurt) {
    fighter.hp = Math.max(1, fighter.hp - costs);
    fighter.invincible = Math.max(fighter.invincible, MOAT.heroInvincible);
  }
}

// its purse washes up on the shore rather than sinking with it
function washAshore(pieces, shore) {
  for (const piece of pieces) {
    Object.assign(piece, { x: shore.x, y: shore.y - 1, vx: shore.side * Math.abs(piece.vx) });
  }
}

// a raider already knocked out just sinks; one still fighting is out at once. Either sinks on
// down through the water, out of sight under its splash, rather than hopping up off it as a body
// knocked out on the road does; the dust of a `dry` bed has him where he lands
export function ringOut(game, raider, { level, shore, dry = false, text = 'Ring out!' }) {
  const height = MOAT.raiderHeight * raider.scale;
  const under = dry ? 0 : height;
  const sinking = { vx: 0, vy: Math.max(0, raider.vy), sinksTo: level + under };

  if (raider.state !== 'ko') {
    const spilled = game.loot.length;

    knockOut(game, raider, Math.sign(raider.vx) || raider.facing);
    washAshore(game.loot.slice(spilled), shore);
    game.score += MOAT.ringOutBonus;
    addFloatText(game, { x: raider.x, y: raider.y - height, text, color: COLORS.gold });
  }

  Object.assign(raider, sinking);
}

export function sinkAway(raider) {
  if (raider.y >= raider.sinksTo) {
    raider.removed = true;
  }
}
