import { GROUND_Y } from '../../config.js';
import { heroNear } from '../coop/heroes.js';
import { onScreen } from '../fighters/arena-bounds.js';
import { missionOf } from './mission.js';
import { spawnRaiderAt } from './spawn-enemy.js';
import { floorBelow } from './terrain.js';

const EDGE = 8;

// the top of whatever stands at x, a wall's or a deck's, or the first surface under `raise`
const postAt = ({ terrain }, { x, raise }) =>
  floorBelow(terrain, x, raise === undefined ? -Infinity : GROUND_Y - raise);

// raiders who stand somewhere from the start (`standing` in a wave: Brick Hods on a wall top) are at
// their posts before the hero has the zone in view, so none of them is seen to appear
export function manPosts(game, zoneIndex = game.stage.zoneIndex) {
  const { stage } = game;
  const waves = missionOf(game).zones[zoneIndex]?.waves ?? [];
  if (stage.posted === zoneIndex || !waves.some((wave) => wave.standing)) {
    return;
  }

  stage.posted = zoneIndex;
  waves.forEach(({ standing = [] }, wave) => {
    for (const post of standing) {
      const raider = spawnRaiderAt(game, post.kind, { x: post.x, y: postAt(game, post) });
      raider.posted = { zone: zoneIndex, wave };
    }
  });
}

const waveHasCome = ({ zoneIndex, waveIndex }, { zone, wave }) =>
  zoneIndex > zone || (zoneIndex === zone && waveIndex >= wave);

// he fights once his wave comes or a blow finds him; one the screen has shut out walks in to it
export function relievePosts(game) {
  for (const raider of game.fighters) {
    const { posted } = raider;
    if (posted && (waveHasCome(game.stage, posted) || raider.hp < raider.maxHp)) {
      raider.posted = null;
      raider.entering = onScreen(game, raider.x, EDGE) !== raider.x;
    }
  }
}

export function keepsPost(game, raider) {
  if (!raider.posted) {
    return false;
  }

  raider.facing = heroNear(game, raider.x).x >= raider.x ? 1 : -1;

  return true;
}
