import { BAT_STREAM } from '../../data/bat-stream.js';
import { heroesOf, inFight } from '../coop/heroes.js';
import { standingEnemies } from '../stage/zones.js';
import { CALM, beginFlurry, callBatStream, settleIn, streamSpec } from './bat-stream.js';

function enterPhase(game, phase) {
  Object.assign(game.batStream, { phase, time: 0 });
  if (phase === 'cross') {
    game.io.sfx('batsCross');
  }
}

const CROSS_SOUND_EVERY = 150;

function settle(game) {
  const { again } = game.batStream;
  Object.assign(game.batStream, CALM);
  if (again) {
    beginFlurry(game, again);
  }
}

function advanceFlurry(game) {
  const stream = game.batStream;
  stream.time++;
  if (stream.phase === 'warn' && stream.time >= stream.warn) {
    enterPhase(game, 'cross');
  } else if (stream.phase === 'cross' && stream.time >= stream.lasts) {
    enterPhase(game, 'clear');
  } else if (stream.phase === 'clear' && stream.time >= BAT_STREAM.clear) {
    settle(game);
  } else if (stream.phase === 'cross' && stream.time % CROSS_SOUND_EVERY === 0) {
    game.io.sfx('batsCross');
  }
}

const isFought = (game) =>
  Boolean(game.arena) && (game.stage.spawnQueue.length > 0 || standingEnemies(game) > 0);

const comesIn = (spec, waveIndex) => waveIndex >= 0 && (spec.waves?.includes(waveIndex) ?? true);

// the clock of the zone's own rhythm starts again with each wave and stands still between them
function keepRhythm(game, spec) {
  const stream = game.batStream;
  const { waveIndex } = game.stage;
  if (stream.wave !== waveIndex) {
    Object.assign(stream, { wave: waveIndex, next: comesIn(spec, waveIndex) ? spec.first : null });
  }

  if (stream.next === null || !isFought(game) || --stream.next > 0) {
    return;
  }

  stream.next = spec.every;
  if (stream.phase === 'calm') {
    beginFlurry(game, { lasts: spec.lasts });
  }
}

function answerCalls(game, spec) {
  const { called } = game.batStream;
  const reached = Math.max(
    ...heroesOf(game)
      .filter(inFight)
      .map((hero) => hero.x),
  );
  for (const call of spec.calls) {
    if (reached >= call.at && !called.has(call.at)) {
      called.add(call.at);
      callBatStream(game, call);
    }
  }
}

export function updateBatStream(game) {
  const stream = game.batStream;
  if (!stream) {
    return;
  }

  settleIn(game);
  const spec = streamSpec(game);
  if (!spec) {
    return;
  }

  if (stream.phase !== 'calm') {
    advanceFlurry(game);
  }

  answerCalls(game, spec);
  keepRhythm(game, spec);
}
