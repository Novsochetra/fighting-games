import { currentZone } from '../../../sim/stage/mission.js';
import { windState } from '../../../sim/stage/wind.js';

const OVER = { phase: 'over', share: 1, strength: 0 };

// a zone's own wind after it has let go, until its next warning
function lastOfBeat({ strength, period, gust, warn }, tick) {
  const rests = tick % period;

  return tick < period
    ? null
    : { ...OVER, rests, since: rests + gust + warn, side: Math.sign(strength) };
}

// the wind as the sim tells it, or, once it has let go, what it set going: how long ago its warning came (`since`) and
// which way it went, so the dust it drove runs on off the screen, and for how long it has let go (`rests`). Null while there
// has been none
export function gustOf(game) {
  const wind = game?.stage ? windState(game) : null;
  if (!wind || wind.phase !== 'calm') {
    return wind;
  }

  const { gale, tickCount } = game;
  if (gale && tickCount >= gale.until) {
    const since = tickCount - gale.from + gale.warn;

    return { ...OVER, since, rests: tickCount - gale.until, side: Math.sign(gale.strength) };
  }

  const beat = currentZone(game)?.wind;

  return beat?.strength ? lastOfBeat(beat, tickCount) : null;
}
