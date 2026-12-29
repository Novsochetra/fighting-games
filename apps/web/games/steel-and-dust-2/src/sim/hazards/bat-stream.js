import { BAT_STREAM } from '../../data/bat-stream.js';
import { clamp } from '../../lib/math.js';
import { currentZone } from '../stage/mission.js';

export const CALM = {
  phase: 'calm',
  time: 0,
  warn: BAT_STREAM.warn,
  lasts: 0,
  again: null,
};

// where the zone's stream is in its flurry: null on a road without one, so such a road plays and
// draws as it always did. `sent` counts the flurries of the run, so no two cross alike
export function createBatStream(mission) {
  return mission.zones.some((zone) => zone.batStream)
    ? { ...CALM, zone: -1, wave: null, next: null, called: new Set(), sent: 0 }
    : null;
}

export const streamSpec = (game) => (game.batStream && currentZone(game)?.batStream) || null;

// the bats of the zone behind are left there
export function settleIn(game) {
  const stream = game.batStream;
  const { zoneIndex } = game.stage;
  if (stream.zone !== zoneIndex) {
    Object.assign(stream, { ...CALM, zone: zoneIndex, wave: null, next: null });
  }
}

export function beginFlurry(game, { lasts, warn = BAT_STREAM.warn }) {
  const stream = game.batStream;
  const sent = stream.sent + 1;
  Object.assign(stream, { ...CALM, phase: 'warn', warn, lasts, sent });
  game.io.sfx('batsStir');
}

// one that crosses already goes on for as long again; once its last bats have set out, another
// flurry follows it instead
function goOn(stream, { lasts, warn }) {
  const left = stream.phase === 'cross' ? stream.lasts - stream.time : Infinity;
  if (stream.phase === 'clear' || left < BAT_STREAM.ending) {
    stream.again = { lasts, warn };
    return;
  }

  const gone = stream.phase === 'cross' ? stream.time : 0;
  stream.lasts = Math.max(stream.lasts, gone + lasts);
}

// calls a flurry at once: a gong's beat, a scripted first one. False where no bats live
export function callBatStream(game, { lasts, warn } = {}) {
  const spec = streamSpec(game);
  if (!spec) {
    return false;
  }

  settleIn(game);
  const wanted = { lasts: lasts ?? spec.lasts, warn };
  if (game.batStream.phase === 'calm') {
    beginFlurry(game, wanted);
  } else {
    goOn(game.batStream, wanted);
  }

  return true;
}

// whatever hangs or burns on the road is blown to the left before the bats
export const flamesLean = (game) => streamShares(game).lean > 0.7;

const ramp = (time, ticks) => clamp(time / ticks, 0, 1);

// how far each part of the flurry has come, 0 to 1: the lean of every flame, the dark, and the push
export function streamShares(game) {
  const stream = game.batStream;
  if (!stream || stream.phase === 'calm') {
    return { lean: 0, dark: 0, push: 0 };
  }

  const { phase, time, lasts } = stream;
  if (phase === 'warn') {
    return { lean: ramp(time, BAT_STREAM.lean), dark: 0, push: 0 };
  }

  if (phase === 'clear') {
    return {
      lean: 1 - ramp(time - 12, BAT_STREAM.lean),
      dark: 1 - ramp(time, BAT_STREAM.darkFall),
      push: 0,
    };
  }

  return {
    lean: 1,
    dark: ramp(time, BAT_STREAM.darkRise),
    push: Math.min(ramp(time, BAT_STREAM.pushRise), ramp(lasts - time, BAT_STREAM.pushFall)),
  };
}
