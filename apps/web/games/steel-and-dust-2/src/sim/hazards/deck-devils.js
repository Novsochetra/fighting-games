import { DECK_DEVIL } from '../../data/deck-devils.js';
import { applyHit } from '../combat/apply-hit.js';
import { heroNear, leadHero } from '../coop/heroes.js';
import { jump } from '../fighters/actions.js';
import { screenEdges } from '../fighters/arena-bounds.js';
import { nudge } from '../fighters/terrain-motion.js';
import { nearestConvoyBoat } from './boat-motion.js';
import { inItsWay, seesItComing } from './drift-logs.js';
import { hazardAttacker } from './hazard-attacker.js';

function raise(game, spec) {
  const x = screenEdges(game).right + DECK_DEVIL.out;
  const boat = nearestConvoyBoat(game, leadHero(game).x);

  game.lakeRaid.devils.push({ ...spec, x, y: boat.y, boat, time: 0, spent: null, struck: [] });
  game.io.sfx('gust', false, { x });
}

// each of the zone's devils sets out once, as the lead hero passes its place (lake-raid.js asks only
// while the boat is under way)
export function raiseDeckDevils(game, zone) {
  const raid = game.lakeRaid;
  for (const spec of zone.dustDevils ?? []) {
    if (leadHero(game).x >= spec.at && !raid.raised?.includes(spec.at)) {
      raid.raised = [...(raid.raised ?? []), spec.at];
      raise(game, spec);
    }
  }
}

const canBePulled = (hero) =>
  !hero.airborne && hero.state !== 'ko' && hero.state !== 'down' && hero.hitstop === 0;

function drawIn(game, devil) {
  const hero = heroNear(game, devil.x);
  const dx = devil.x - hero.x;
  const near = Math.abs(dx) < DECK_DEVIL.pullReach && Math.abs(dx) > 4;
  if (near && hero.y === devil.y && canBePulled(hero)) {
    nudge(game.terrain, hero, Math.sign(dx) * devil.pull);
  }
}

// it throws a hero and a raider alike, along the way it goes: from the bow back over the deck
function strike(game, devil, target) {
  devil.struck.push(target);
  const side = target.side === 'player' ? 'enemy' : 'player';
  const attacker = hazardAttacker({ x: devil.x, direction: Math.sign(devil.drift), side }, 'none');
  const move = { ...DECK_DEVIL.hit, damage: devil.damage };
  const landed = applyHit(game, { attacker, target, move, x: target.x, y: target.y - 14 });
  if (landed && target.side === 'player') {
    devil.spent = devil.time;
  }
}

function cross(game, devil) {
  for (const fighter of game.fighters.filter((one) => !one.aboard && !one.def?.boss)) {
    const inReach = inItsWay(devil, fighter, DECK_DEVIL) && !devil.struck.includes(fighter);
    if (inReach) {
      strike(game, devil, fighter);
    } else if (seesItComing(devil, fighter, DECK_DEVIL)) {
      jump(game, fighter, { vy: DECK_DEVIL.hopVy, vx: DECK_DEVIL.hopSpeed });
    }
  }
}

function drift(game, devil) {
  devil.x += devil.drift;
  devil.time++;
  if (devil.spent !== null) {
    return;
  }

  drawIn(game, devil);
  if (devil.damage > 0) {
    cross(game, devil);
  }
}

const isGone = ({ x, time, spent }, left) =>
  x < left - DECK_DEVIL.out || (spent !== null && time - spent > DECK_DEVIL.grow);

export function updateDeckDevils(game) {
  const raid = game.lakeRaid;
  if (!raid.devils.length) {
    return;
  }

  for (const devil of raid.devils) {
    drift(game, devil);
  }

  const { left } = screenEdges(game);
  raid.devils = raid.devils.filter((devil) => !isGone(devil, left));
}
