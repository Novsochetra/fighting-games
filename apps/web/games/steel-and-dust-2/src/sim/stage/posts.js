import { GROUND_Y } from '../../config.js';
import { heroNear } from '../coop/heroes.js';
import { onScreen } from '../fighters/arena-bounds.js';
import { onOneLevel } from '../fighters/terrain-motion.js';
import { leaveBehind, rememberPost, staysBehind } from './left-behind.js';
import { missionOf } from './mission.js';
import { spawnRaiderAt } from './spawn-enemy.js';
import { floorBelow } from './terrain.js';
import { postsOf } from './wave-raiders.js';

const EDGE = 8;
const MET = 40;

// the top of whatever stands at x, a wall's or a deck's, or the first surface under `raise`
const postAt = ({ terrain }, { x, raise }) =>
  floorBelow(terrain, x, raise === undefined ? -Infinity : GROUND_Y - raise);

// raiders who stand somewhere from the start (`standing` in a wave: Brick Hods on a wall top) are at
// their posts before the hero has the zone in view, so none of them is seen to appear
export function manPosts(game, zoneIndex = game.stage.zoneIndex) {
  const { stage } = game;
  const waves = missionOf(game).zones[zoneIndex]?.waves ?? [];
  if (stage.posted === zoneIndex || !waves.some((wave) => postsOf(game, wave).length)) {
    return;
  }

  stage.posted = zoneIndex;
  waves.forEach((spec, wave) => {
    for (const post of postsOf(game, spec)) {
      const raider = spawnRaiderAt(game, post.kind, { x: post.x, y: postAt(game, post) });
      raider.posted = { zone: zoneIndex, wave };
    }
  });
}

const waveHasCome = ({ zoneIndex, waveIndex }, { zone, wave }) =>
  zoneIndex > zone || (zoneIndex === zone && waveIndex >= wave);

const isStruck = ({ hp, maxHp }) => hp < maxHp;

function isMet(game, raider) {
  const hero = heroNear(game, raider.x);

  return Math.abs(hero.x - raider.x) <= MET && onOneLevel(game.terrain, hero, raider);
}

// on a road with `alertPosts` (on its mission) a hero who has run on ahead of the waves
// and stands right by him wakes him too, before his own wave
const isWoken = (game, raider) =>
  Boolean(missionOf(game).alertPosts) && (isMet(game, raider) || isStruck(raider));

function relieve(game, raider) {
  const { posted } = raider;
  const isEarly = isWoken(game, raider);
  const isDue = isEarly || isStruck(raider);
  if (isDue || (waveHasCome(game.stage, posted) && !staysBehind(game, raider))) {
    Object.assign(raider, { posted: null, ...(isEarly && { ownWave: posted }) });
    Object.assign(raider, rememberPost(game, raider, posted));
    raider.entering = onScreen(game, raider.x, EDGE) !== raider.x;
  }
}

const isAtPost = ({ posted }) => Boolean(posted) && posted.leftWith === undefined;

// he fights once his wave comes or a blow finds him; one the screen has shut out walks in to it
export function relievePosts(game) {
  game.fighters.filter(isAtPost).forEach((raider) => relieve(game, raider));
  leaveBehind(game);
}

// one still at his post, or woken there before his own wave, holds back none of the waves before it
export const isBeforeHisWave = ({ stage }, { posted, ownWave }) =>
  Boolean(posted) || Boolean(ownWave && !waveHasCome(stage, ownWave));

// at his post he only turns to watch the hero come
export function keepsPost(game, raider) {
  if (!raider.posted) {
    return false;
  }

  raider.facing = heroNear(game, raider.x).x >= raider.x ? 1 : -1;

  return true;
}
