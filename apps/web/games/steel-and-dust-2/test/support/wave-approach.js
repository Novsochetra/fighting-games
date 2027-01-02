import { ENEMY_TYPES } from '../../src/data/enemies/enemy-types.js';
import { SMOKE_CARRIER_TUNING } from '../../src/data/smoke-carrier.js';
import { selectMission, startPlay } from '../../src/sim/stage/flow.js';
import { floorBelow } from '../../src/sim/stage/terrain.js';
import { stand } from './ride-game.js';
import { createTestGame, runTicks } from './test-game.js';

const VIEW = 384;
// near enough to strike or be struck; one who throws comes within the reach it throws from, and one
// who leaps or casts a hook within the reach of that
const REACH = 76;
const LONG_ENOUGH = 1500;

export function reachOf(kind) {
  const { ranged, range, lungeRange = [] } = ENEMY_TYPES[kind];

  // a smoke carrier stays as far off as he throws his pots
  if (kind === 'smoker') {
    return SMOKE_CARRIER_TUNING.throwTo;
  }

  return ranged ? range + 40 : Math.max(REACH, lungeRange[1] ?? 0);
}

function gameAtWave(mission, { zone, waveIndex }) {
  const game = createTestGame();
  selectMission(game, mission.index);
  startPlay(game);
  game.gateRun = null;
  Object.assign(game.stage, {
    zoneIndex: mission.zones.indexOf(zone),
    waveIndex: waveIndex - 1,
    waveDelay: 0,
    spawnQueue: [],
    roadFrom: zone.left,
  });
  game.fighters = [game.player];
  game.arena = { left: zone.left, right: zone.right };

  return game;
}

// those at the posts of the next zone wait for their own fight
const isOfWave =
  ({ zoneIndex, waveIndex }) =>
  ({ posted }) =>
    !posted || (posted.zone === zoneIndex && posted.wave === waveIndex);

// the raiders at the posts of the waves before this one are beaten by the time it comes
function sendAwayEarlier(game, waves) {
  const posts = waves.flatMap(({ standing = [] }) => standing.map(({ x }) => x));
  runTicks(game, 1);
  game.fighters = game.fighters.filter(
    (fighter) => fighter === game.player || !posts.some((x) => Math.abs(x - fighter.x) < 4),
  );
}

// whoever has come near leaves the road, as if beaten, so that the next of the wave comes in
function watchThemCome(game, waveIndex) {
  const wave = { zoneIndex: game.stage.zoneIndex, waveIndex };
  const closest = new Map();
  const gapOf = ({ x, y }) => Math.hypot(x - game.player.x, y - game.player.y);
  for (let i = 0; i < LONG_ENOUGH; i++) {
    Object.assign(game.player, { invincible: 99, hp: game.player.maxHp });
    runTicks(game, 1);

    const raiders = game.fighters.filter(({ side }) => side === 'enemy').filter(isOfWave(wave));
    raiders.forEach((raider) =>
      closest.set(raider, Math.min(closest.get(raider) ?? Infinity, gapOf(raider))),
    );
    game.fighters = [
      game.player,
      ...raiders.filter((raider) => raider.posted || closest.get(raider) >= reachOf(raider.kind)),
    ];
  }

  return [...closest].map(([{ kind, x, y }, gap]) => ({
    kind,
    gap,
    place: `${kind} ${Math.round(gap)} off, last at ${Math.round(x)}, ${Math.round(y)}`,
  }));
}

// how near each raider of a wave gets to a hero who is held unhurt and still at road x, on the
// lowest floor there or the highest (`onTop`), so that only the raiders' own ways bring them to him
export function approachesOf(mission, { zone, waveIndex, x, onTop }) {
  const game = gameAtWave(mission, { zone, waveIndex });
  stand(game, game.player, x);
  if (onTop) {
    game.player.y = floorBelow(game.terrain, x, -Infinity);
  }

  game.camera.x = Math.max(zone.left, Math.min(zone.right - VIEW, x - 160));

  sendAwayEarlier(game, zone.waves.slice(0, waveIndex));

  return watchThemCome(game, waveIndex);
}
