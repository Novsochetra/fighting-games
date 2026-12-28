import { playOneShot } from './one-shot.js';
import { hallOf } from '../context/hall.js';
import { callsNow, createCalls, playCall, readyCall } from './weather/calls.js';
import {
  dripNow,
  gateCues,
  playDrip,
  playThunder,
  readyThunder,
  shutCues,
  thunderNow,
} from './weather/cues.js';
import { chirpNow, playChirp } from './weather/crickets.js';
import { loudestWeather, missionWeather, weatherAt } from './weather/levels.js';
import { startNext, steerVoices, stopVoices } from './weather/voices.js';

// making a sound takes a phone a good part of a frame, so they are made one by one as a road starts
const MAKE_GAP = 0.3;
const ECHO_EASE = 0.4;

export function createWeather() {
  return {
    voices: {},
    cues: null,
    nextDrip: 0,
    nextChirp: 0,
    nextMade: 0,
    thunder: null,
    calls: createCalls(),
    echo: 0,
  };
}

function makeSounds(audio, zones) {
  const { weather, context } = audio;
  if (context.currentTime < weather.nextMade) {
    return;
  }

  weather.nextMade = context.currentTime + MAKE_GAP;
  const made = startNext(audio, weather.voices, loudestWeather(zones));
  if (!made && !readyCall(audio, zones) && zones.some(({ ambience }) => ambience.thunder)) {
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

  if (chirpNow(weather, { level: levels.crickets, now: start })) {
    playOneShot(audio, (live) => playChirp(live, { destination, start, level: levels.crickets }));
  }

  for (const name of callsNow(weather, { game, every: levels.calls, now: start })) {
    playOneShot(audio, (live) => playCall(live, { audio, name, destination, start }));
  }

  const buffer = weather.thunder;
  if (buffer && levels.thunder && thunderNow(levels.thunder, game.tickCount)) {
    playOneShot(audio, (live) => playThunder(live, { destination, buffer, start }));
  }
}

function steerEcho(audio, echo) {
  const { weather, context } = audio;
  if (Math.abs(echo - weather.echo) > 0.01 || (!echo && weather.echo)) {
    weather.echo = echo;
    hallOf(audio).blows.gain.setTargetAtTime(echo, context.currentTime, ECHO_EASE);
  }
}

function silence(audio) {
  const { weather } = audio;
  steerEcho(audio, 0);
  stopVoices(weather.voices);
  shutCues(audio);
  weather.voices = {};
}

// through the effects' own bus, so their volume and mute rule the weather too
export function updateWeather(audio, game) {
  const { context, weather } = audio;
  if (!context || context.state !== 'running') {
    return;
  }

  const zones = game.mode === 'title' ? [] : missionWeather(game);
  if (!zones.length) {
    silence(audio);

    return;
  }

  const levels = weatherAt(game);
  try {
    makeSounds(audio, zones);
    steerVoices(weather.voices, levels, context.currentTime);
    playCues(audio, game, levels);
    steerEcho(audio, levels.echo);
  } catch {
    // a node the browser refuses must not stop the game
  }
}
