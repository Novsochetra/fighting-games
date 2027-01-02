import { ULT_MAX } from '../../config.js';
import { HINTS } from '../../data/hints.js';
import { createGame } from '../create-game.js';
import { createFighter } from '../fighters/create-fighter.js';
import { refreshPose } from '../pose/refresh-pose.js';
import { groundAt } from '../stage/terrain.js';
import { selectMission } from '../stage/flow.js';
import { missionOf } from '../stage/mission.js';

// on the road before a mission's first fight, or from where the mission says (`demoFrom`): flat, and no
// raider of its own comes there
const HERO_X = 96;
const NEAR = [22];
const TOUGH = 9999;

// no road's own rules, so bodies part as they do on most roads and a blow placed to land does on all
const PLAIN_CROWD = {};

const allSeen = () => Object.fromEntries(Object.keys(HINTS).map((id) => [id, 1]));

// one who stands behind his board for good (brains/enemy/braced.js) neither walks nor strikes
function placeRaider(game, x) {
  const raider = createFighter('enemy', 'grunt', x, groundAt(game.terrain, x));
  Object.assign(raider, { facing: x < game.player.x ? 1 : -1, hp: TOUGH, maxHp: TOUGH });
  Object.assign(raider.ai, { braces: Infinity, braced: true });
  refreshPose(raider);
  game.fighters.push(raider);
}

// a terrace behind a road's start would catch a blow that comes down from the sky
const withoutTerraces = (terrain) => ({
  ...terrain,
  platforms: terrain.platforms.filter(({ bare }) => !bare),
});

// the zones behind the place are over, so none of them starts a fight there
function standAt(game, from) {
  const { player, camera, stage, terrain } = game;
  const { zones } = missionOf(game);
  player.x = from + HERO_X;
  player.y = groundAt(terrain, player.x);
  camera.x = from;
  Object.assign(stage, { roadFrom: from, zoneIndex: zones.findIndex(({ at }) => at > player.x) });
}

export function setUpDemo(game, demo) {
  selectMission(game, game.missionIndex);
  Object.assign(game, {
    mode: 'play',
    crates: [],
    ultMeter: ULT_MAX,
    openGround: withoutTerraces(game.terrain),
  });
  standAt(game, missionOf(game).demoFrom ?? 0);

  const { raiders = NEAR } = demo;
  raiders.forEach((offset) => placeRaider(game, game.player.x + offset));
}

// a game of its own beside the player's, on the same road, that makes no sound and saves nothing
export function createDemoGame({ settings, device, missionIndex }, { heroId, demo }) {
  const game = createGame({
    settings: { ...settings, hero: heroId, difficulty: 1, training: false, hitboxes: false },
    device,
    records: { bestCombo: 0, bestScore: 0 },
    hintsSeen: allSeen(),
    io: {},
  });
  Object.assign(game, { missionIndex, crowdRules: PLAIN_CROWD });
  setUpDemo(game, demo);

  return game;
}
