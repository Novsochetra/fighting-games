import { BOMB } from '../../data/lake-hazards.js';
import { applyHit } from '../combat/apply-hit.js';
import { hurtBox, overlaps } from '../combat/boxes.js';
import { shake } from '../fx/camera-fx.js';
import { addSplash } from '../summons/splashes.js';
import { platformUnder } from '../stage/terrain.js';
import { hullBox, sinkRaiderBoat } from './boat-wreck.js';
import { downGyro } from './gyro-down.js';
import { hazardAttacker } from './hazard-attacker.js';
import { isRaider, throwOverboard } from './overboard.js';

const BLAST_TICKS = 34;
const SPOUT_TICKS = 36;

function blastArea({ x, y }) {
  return { x: x - BOMB.reach, y: y - BOMB.rise, width: BOMB.reach * 2, height: BOMB.rise + 8 };
}

// the raiders it catches go over the side; the hero is thrown down, unless it was the hero's own
// bomb, hit back
function strike(game, bomb, target) {
  const direction = target.x >= bomb.x ? 1 : -1;
  if (isRaider(target)) {
    throwOverboard(game, target, { direction, bonus: BOMB.raiderBonus });
    return;
  }

  if (target.side === 'player' && !bomb.batted) {
    const attacker = hazardAttacker({ x: bomb.x, direction, side: 'enemy' }, 'none');
    applyHit(game, { attacker, target, move: BOMB.hero, x: target.x, y: target.y - 16 });
  }
}

function setAlight(game, bomb) {
  const deck = platformUnder(game.terrain, bomb.x, bomb.y);
  if (deck) {
    game.lakeRaid.fires.push({ deck, dx: bomb.x - deck.x, time: 0, singe: 0 });
  }
}

export function explode(game, bomb, gyro = null) {
  const area = blastArea(bomb);
  for (const target of game.fighters.slice()) {
    const body = hurtBox(target);
    if (body && overlaps(area, body)) {
      strike(game, bomb, target);
    }
  }

  if (gyro) {
    downGyro(game, gyro);
  }

  for (const boat of game.boats.filter((one) => one.raiders && overlaps(area, hullBox(one)))) {
    sinkRaiderBoat(game, boat);
  }

  game.lakeRaid.blasts.push({ x: bomb.x, y: bomb.y, time: 0 });
  setAlight(game, bomb);
  shake(game, 4, 14);
  game.flashTime = Math.max(game.flashTime, 3);
  game.io.sfx('boom', false, { x: bomb.x });
}

export function splashDown(game, bomb) {
  addSplash(game, { x: bomb.x, y: bomb.y });
  game.lakeRaid.rings.push({ x: bomb.x, y: bomb.y, time: 0 });
  game.lakeRaid.spouts.push({ x: bomb.x, y: bomb.y, time: 0 });
  game.io.sfx('splash', false, { x: bomb.x });
}

export function updateBlasts(game) {
  const raid = game.lakeRaid;
  for (const effect of [...raid.blasts, ...raid.fires, ...raid.rings, ...raid.spouts]) {
    effect.time++;
  }

  raid.blasts = raid.blasts.filter((blast) => blast.time < BLAST_TICKS);
  raid.rings = raid.rings.filter((ring) => ring.time < BLAST_TICKS * 2);
  raid.spouts = raid.spouts.filter((spout) => spout.time < SPOUT_TICKS);
  raid.fires = raid.fires.filter((fire) => fire.time < BOMB.fireTicks && fire.deck.afloat);
}
