import { VIEW_WIDTH } from '../../config.js';
import { FLOOD } from '../../data/flood.js';
import { goesUnder } from '../bosses/yield.js';
import { bossTurned } from '../brains/enemy/boss-kit.js';
import { heroesOf, inFight, leadHero } from '../coop/heroes.js';
import { isFightOver } from '../stage/loot-time.js';
import { floorBelow } from '../stage/terrain.js';
import { standingEnemies } from '../stage/zones.js';
import { fillBasin, settleBasin } from './basins.js';
import { rideDecks } from './flood-decks.js';
import { easeLevel, floodTarget, wavesBefore, wavesDone } from './flood-target.js';

function progressOf(game, flood) {
  const { stage } = game;
  const clear = !stage.spawnQueue.length && standingEnemies(game) === 0;
  const over = isFightOver(game);
  const done = wavesDone(flood, { ...stage, inside: Boolean(game.arena) || over, clear });
  const fighting = stage.zoneIndex === flood.zone && Boolean(game.arena) && !clear;

  return {
    done: over && flood.boss ? flood.floors.length : done,
    fighting: fighting && done < flood.floors.length,
    turned: flood.boss && (over ? goesUnder(game) : bossTurned(game.boss)),
    x: leadHero(game).x,
  };
}

// a rise never takes a hero off his own feet: it waits, a wading depth over the lowest floor one of
// them is on, until he has climbed on. Won, the fight's last rise washes him ashore instead
function heldFor(game, flood) {
  if (flood.boss && isFightOver(game)) {
    return -Infinity;
  }

  const floors = heroesOf(game)
    .filter((hero) => inFight(hero) && hero.x >= flood.from && hero.x < flood.to)
    .map((hero) => floorBelow(game.terrain, hero.x, hero.y));

  return Math.max(-Infinity, ...floors) - FLOOD.wade + 1;
}

function climb(game, flood) {
  const over = flood.boss && isFightOver(game);
  // a boss's water comes and goes as he bids, all other water only ever climbs
  if (flood.target > flood.level) {
    flood.level = easeLevel(flood.level, flood.target, over ? FLOOD.drains : FLOOD);
  } else if (over || !flood.surge?.leads) {
    const goal = Math.min(flood.level, Math.max(flood.target, heldFor(game, flood)));
    flood.level = easeLevel(flood.level, goal, over ? FLOOD.called : FLOOD);
  }
}

// the surge that tells a rise runs in from the left; the water climbs behind its crest
function runSurge(game, flood) {
  const { surge } = flood;
  if (!surge) {
    return;
  }

  surge.x += FLOOD.surgeSpeed;
  surge.leads = surge.leads && surge.x < leadHero(game).x + FLOOD.surgePast;
  if (surge.x > game.camera.x + VIEW_WIDTH + FLOOD.surgeOff * 2) {
    flood.surge = null;
  }
}

function setTarget(game, flood, target) {
  if (flood.target - target >= FLOOD.surgeFrom) {
    flood.surge = { x: game.camera.x - FLOOD.surgeOff, leads: true };
    game.io.sfx('tide', false, { x: leadHero(game).x });
  }

  flood.target = target;
}

// the road's next zone, seen from this one, shows one water with it and no step at its edge: until a
// hero comes there its flood lies no higher than the one it is joined to
function lieLevel(game, flood) {
  const before = game.terrain.floods?.find(({ zone }) => zone === flood.zone - 1);
  const isAhead = Boolean(flood.joined?.before) && game.stage.zoneIndex < flood.zone;
  if (!isAhead || !before || before.lake) {
    return false;
  }

  flood.level = Math.max(flood.levels[0], before.level);

  return true;
}

export function raise(game, flood) {
  if (lieLevel(game, flood)) {
    return;
  }

  const progress = progressOf(game, flood);
  if (flood.basin) {
    fillBasin(game, flood, progress.done);
    return;
  }

  flood.fought = progress.fighting ? flood.fought + 1 : 0;

  const wanted = floodTarget(flood, { ...progress, fought: flood.fought });
  setTarget(game, flood, flood.boss ? wanted : Math.min(flood.target, wanted));

  runSurge(game, flood);
  climb(game, flood);
}

// every water stands at once where a hero set down at `x` would find it: the tour's seek
export function settleFloods(game, x) {
  for (const flood of game.terrain.floods ?? []) {
    const done = wavesBefore(flood, { zoneIndex: game.stage.zoneIndex, x });
    if (flood.basin) {
      settleBasin(flood, done);
      continue;
    }

    const level = floodTarget(flood, { done, fighting: false, fought: 0, turned: false, x });
    Object.assign(flood, { level, target: level, fought: 0, surge: null, stirs: [] });
    lieLevel(game, flood);
  }

  if (game.terrain.floods) {
    rideDecks(game);
  }
}
