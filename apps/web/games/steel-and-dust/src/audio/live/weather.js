import { playOneShot } from './one-shot.js';
import {
  closeCues,
  dripNow,
  gateCues,
  playDrip,
  playThunder,
  readyThunder,
  thunderNow,
} from './weather/cues.js';
import { loudestWeather, missionWeather, weatherAt } from './weather/levels.js';
import { startNext, steerVoices, stopVoices } from './weather/voices.js';

// making a sound takes a phone a good part of a frame, so they are made one by one as a road starts
const MAKE_GAP = 0.3;

export function createWeather() {
  return { voices: {}, cues: null, nextDrip: 0, nextMade: 0, thunder: null };
}

function makeSounds(audio, zones) {
  const { weather, context } = audio;
  if (context.currentTime < weather.nextMade) {
    return;
  }

  weather.nextMade = context.currentTime + MAKE_GAP;
  const made = startNext(audio, weather.voices, loudestWeather(zones));
  if (!made && zones.some(({ ambience }) => ambience.thunder)) {
    readyThunder(audio);
  }
}

function playCues(audio, game, levels) {
  const { weather, context } = audio;
  const destination = gateCues(audio, game.mode === 'play');
  const start = context.currentTime;
  if (dripNow(weather, { cave: levels.cave, now: start })) {
    playOneShot(audio, (live) => playDrip(live, { destination, start, level: levels.cave }));
  }

  const buffer = weather.thunder;
  if (buffer && levels.thunder && thunderNow(levels.thunder, game.tickCount)) {
    playOneShot(audio, (live) => playThunder(live, { destination, buffer, start }));
  }
}

function silence(weather) {
  stopVoices(weather.voices);
  closeCues(weather);
  weather.voices = {};
}

// once a tick: the sound of the zone's weather (`ambience`: rain, running water, a cave's hum and
// drips, thunder), through the effects' own bus, so their volume and mute rule it too. A road that
// names none builds nothing
export function updateWeather(audio, game) {
  const { context, weather } = audio;
  if (!context || context.state !== 'running') {
    return;
  }

  const zones = game.mode === 'title' ? [] : missionWeather(game);
  if (!zones.length) {
    silence(weather);

    return;
  }

  const levels = weatherAt(game);
  try {
    makeSounds(audio, zones);
    steerVoices(weather.voices, levels, context.currentTime);
    playCues(audio, game, levels);
  } catch {
    // a node the browser refuses must not stop the game
  }
}
