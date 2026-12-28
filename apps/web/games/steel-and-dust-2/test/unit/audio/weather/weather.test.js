import { afterEach, describe, expect, it } from 'vitest';
import { buildChain } from '../../../../src/audio/context/build-chain.js';
import { createWeather, updateWeather } from '../../../../src/audio/live/weather.js';
import { dripNow, thunderNow } from '../../../../src/audio/live/weather/cues.js';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { cloudFlashAt } from '../../../../src/render/scene/ambient/cloud-flash.js';
import {
  advanceTo,
  connectedNodes,
  createFakeAudioContext,
  nodesOfKind,
  reaches,
} from '../fake-audio-context.js';

const [zone] = MISSIONS[0].zones;

function runningAudio() {
  const context = createFakeAudioContext({ state: 'running' });
  const audio = { context, chain: buildChain(context), weather: createWeather() };
  context.nodes.length = 0;

  return audio;
}

const gameIn = (mode = 'play', tickCount = 1) => ({
  mode,
  tickCount,
  missionIndex: 0,
  camera: { x: zone.left },
  stage: { zoneIndex: 0 },
});

// plays on until every sound the road asks for has been made
function playOn(audio, game, seconds = 3) {
  for (let i = 0; i < seconds * 10; i++) {
    audio.context.currentTime += 0.1;
    updateWeather(audio, game);
  }
}

const loopsOf = ({ context }) => nodesOfKind(context, 'bufferSource').filter(({ loop }) => loop);
const lastLevel = (voice) => voice.volume.gain.events.at(-1)[1];

afterEach(() => {
  delete zone.ambience;
});

describe("the sound of a zone's weather", () => {
  it('builds nothing on a road that names none', () => {
    const audio = runningAudio();
    playOn(audio, gameIn());

    expect(audio.context.nodes).toEqual([]);
  });

  it('loops its rain from both sides through the effects bus, each sound made once', () => {
    zone.ambience = { rain: 0.8 };
    const audio = runningAudio();
    playOn(audio, gameIn());

    expect(Object.keys(audio.weather.voices)).toEqual(['patter', 'downpour']);
    expect(loopsOf(audio)).toHaveLength(4);
    expect(loopsOf(audio).every((node) => reaches(node, audio.chain.effectsBus))).toBe(true);
  });

  it('hears a dry wind as one loop of its own, not as the wind in the leaves', () => {
    zone.ambience = { dryWind: 1 };
    const audio = runningAudio();
    playOn(audio, gameIn());

    expect(Object.keys(audio.weather.voices)).toEqual(['breeze']);
    expect(lastLevel(audio.weather.voices.breeze)).toBeGreaterThan(0);
  });

  it('makes no two sounds in one tick', () => {
    zone.ambience = { rain: 1, water: 1, cave: 1 };
    const audio = runningAudio();
    updateWeather(audio, gameIn());
    updateWeather(audio, gameIn());

    expect(Object.keys(audio.weather.voices)).toHaveLength(1);
  });

  it('thickens from single drops to a sheet of rain', () => {
    const levelsAt = (rain) => {
      zone.ambience = { rain };
      const audio = runningAudio();
      playOn(audio, gameIn());
      const { patter, downpour } = audio.weather.voices;

      return lastLevel(downpour) / lastLevel(patter);
    };

    expect(levelsAt(1)).toBeGreaterThan(levelsAt(0.2) * 5);
  });

  it('goes silent in a pause and comes back after it', () => {
    zone.ambience = { water: 1 };
    const audio = runningAudio();
    playOn(audio, gameIn());
    const loud = lastLevel(audio.weather.voices.stream);
    playOn(audio, gameIn('pause'));

    expect(loud).toBeGreaterThan(0);
    expect(lastLevel(audio.weather.voices.stream)).toBe(0);

    playOn(audio, gameIn());
    expect(lastLevel(audio.weather.voices.stream)).toBe(loud);
  });

  it('asks for a level only as it changes', () => {
    zone.ambience = { water: 1 };
    const audio = runningAudio();
    playOn(audio, gameIn(), 10);

    expect(audio.weather.voices.stream.volume.gain.events).toHaveLength(1);
  });

  it('lets its nodes go on the title', () => {
    zone.ambience = { rain: 1, cave: 0.5 };
    const audio = runningAudio();
    playOn(audio, gameIn(), 1);
    playOn(audio, gameIn('title'), 1);
    advanceTo(audio.context, audio.context.currentTime);

    expect(loopsOf(audio).every(({ disconnected, stops }) => disconnected && stops.length)).toBe(
      true,
    );
    expect(audio.weather.voices).toEqual({});
  });

  it('gives blows back from the walls of a zone with an echo, and none in a pause or on the title', () => {
    zone.ambience = { echo: 0.4 };
    const audio = runningAudio();
    const { effectsBus } = audio.chain;
    playOn(audio, gameIn());
    const { blows, room } = audio.chain.hall;
    const echo = () => blows.gain.events.at(-1)[1];

    expect(reaches(effectsBus, room)).toBe(true);
    expect(reaches(room, audio.context.destination)).toBe(true);
    expect(echo()).toBe(0.4);

    playOn(audio, gameIn('pause'));
    expect(echo()).toBe(0);
    playOn(audio, gameIn());
    expect(echo()).toBe(0.4);
    playOn(audio, gameIn('title'));
    expect(echo()).toBe(0);
  });

  it('waits for the first tap', () => {
    zone.ambience = { rain: 1 };
    const audio = runningAudio();
    audio.context.state = 'suspended';
    playOn(audio, gameIn());

    expect(connectedNodes(audio.context)).toEqual([]);
  });
});

describe('a cave', () => {
  it('drips now and then, more often the more of a cave it is', () => {
    const dripsIn = (cave) => {
      const weather = createWeather();
      const ticks = Array.from({ length: 6000 }, (_, i) => i / 60);

      return ticks.filter((now) => dripNow(weather, { cave, now })).length;
    };

    expect(dripsIn(1)).toBeGreaterThan(35);
    expect(dripsIn(1)).toBeLessThan(200);
    expect(dripsIn(0.4)).toBeLessThan(dripsIn(1));
    expect(dripsIn(0)).toBe(0);
  });

  it('gives each drip back in echoes', () => {
    zone.ambience = { cave: 1 };
    const audio = runningAudio();
    updateWeather(audio, gameIn());

    expect(nodesOfKind(audio.context, 'oscillator')).toHaveLength(4);
  });
});

describe('crickets', () => {
  it('are made a chirp at a time, through the same gate as the other sounds of a place', () => {
    zone.ambience = { crickets: 1 };
    const audio = runningAudio();
    updateWeather(audio, gameIn());
    const chirp = nodesOfKind(audio.context, 'oscillator');

    expect(chirp.length).toBeGreaterThan(0);
    expect(chirp.every((node) => reaches(node, audio.weather.cues.gate))).toBe(true);
  });
});

describe('the title', () => {
  it('hushes a drip that has begun, and lets it go only once it has ended', () => {
    zone.ambience = { cave: 1 };
    const audio = runningAudio();
    updateWeather(audio, gameIn());
    const [drip] = nodesOfKind(audio.context, 'oscillator');
    const { gate } = audio.weather.cues;
    updateWeather(audio, gameIn('title'));

    expect(gate.gain.events.at(-1)[1]).toBe(0);
    expect(reaches(drip, audio.context.destination)).toBe(true);

    advanceTo(audio.context, audio.context.currentTime + 3);
    expect(drip.disconnected).toBe(true);
  });
});

describe('a pause', () => {
  it('shuts off a drip or a roll of thunder that has begun, and lets it out again after', () => {
    zone.ambience = { cave: 1 };
    const audio = runningAudio();
    updateWeather(audio, gameIn());
    const [echo] = nodesOfKind(audio.context, 'oscillator');
    const { gate } = audio.weather.cues;
    updateWeather(audio, gameIn('pause'));
    updateWeather(audio, gameIn('pause'));
    updateWeather(audio, gameIn());

    expect(reaches(echo, gate)).toBe(true);
    expect(gate.gain.events.map(([, level]) => level)).toEqual([0, 1]);
  });
});

describe('thunder', () => {
  it('comes with the flash the sky shows, a moment after it', () => {
    const period = 700;
    const flashes = Array.from({ length: 7000 }, (_, tick) => tick).filter((tick) =>
      thunderNow(period, tick),
    );
    zone.ambience = { rain: 0.5, thunder: period };
    const audio = runningAudio();
    playOn(audio, gameIn());
    const now = audio.context.currentTime;
    updateWeather(audio, gameIn('play', flashes[0]));
    const roll = nodesOfKind(audio.context, 'bufferSource').find(({ loop }) => !loop);

    expect(flashes).toHaveLength(10);
    expect(flashes.every((tick) => cloudFlashAt({ period }, tick).age === 0)).toBe(true);
    expect(roll.starts[0][0] - now).toBeGreaterThan(0.5);
    expect(roll.starts[0][0] - now).toBeLessThan(2);
  });
});
