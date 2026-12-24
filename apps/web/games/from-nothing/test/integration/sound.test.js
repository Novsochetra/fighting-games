import { beforeEach, describe, expect, it } from 'vitest';
import { createPlayer } from '../../src/sound/player.js';
import { createSound } from '../../src/sound/sound.js';

const GROUND = {
  mode: 'ground',
  isGrounded: true,
  wind: 0.5,
  rain: 0,
  air: 1,
  height: 0,
  aboveSea: 90,
  lift: 0,
  pace: 0,
  rise: 0,
  stride: 0,
  isLampOn: true,
};

let made;
let isMuted;
let kept;

class FakeHowl {
  constructor({ src }) {
    this.file = src[0];
    this.playing = new Map();
    this.played = [];
    made.push(this);
  }

  play(what) {
    if (typeof what === 'number') {
      this.playing.set(what, 0);
      return what;
    }

    this.played.push(what);
    this.playing.set(this.played.length, 0);

    return this.played.length;
  }

  volume(level, id) {
    this.playing.set(id, level);
  }

  pause(id) {
    this.playing.delete(id);
  }
}

const Howler = { mute: (on) => (isMuted = on) };
const storage = {
  getItem: (key) => kept.get(key) ?? null,
  setItem: (key, value) => kept.set(key, value),
};
const start = (keeper = storage) =>
  createSound({ player: createPlayer({ Howl: FakeHowl, Howler }), storage: keeper });
const file = (name) => made.find((howl) => howl.file.endsWith(`/${name}.mp3`));
const hearFor = (sound, scene, seconds) => {
  for (let i = 0; i < seconds * 60; i += 1) {
    sound.hear(scene, 1 / 60);
  }
};

beforeEach(() => {
  made = [];
  isMuted = null;
  kept = new Map();
});

describe('the sound of the game', () => {
  it('loads a song only when its place is reached', () => {
    const sound = start();
    expect(made.map((howl) => howl.file)).toEqual(['assets/sound/cues.mp3']);

    hearFor(sound, { mode: 'orbit' }, 1);

    expect(file('drift')).toBeTruthy();
    expect(file('first-steps')).toBeUndefined();
  });

  it('fades from one song to the next, and stops the one it left', () => {
    const sound = start();
    hearFor(sound, { mode: 'orbit' }, 6);
    hearFor(sound, GROUND, 0.5);

    expect(file('drift').playing.size).toBe(1);
    expect(file('first-steps').playing.size).toBe(1);

    hearFor(sound, GROUND, 9);

    expect(file('drift').playing.size).toBe(0);
    expect([...file('first-steps').playing.values()]).toEqual([sound.settings.music]);
  });

  it('goes on with a song it paused, and does not start it twice', () => {
    const sound = start();
    hearFor(sound, { mode: 'orbit' }, 6);
    hearFor(sound, GROUND, 9);
    hearFor(sound, { mode: 'orbit' }, 6);

    expect(file('drift').played).toEqual(['whole']);
    expect(file('drift').playing.size).toBe(1);
  });

  it('is quiet when turned off, plays no cue, and remembers it', () => {
    const sound = start();
    sound.set({ isOn: false });
    sound.cue('press');

    expect(isMuted).toBe(true);
    expect(file('cues').played).toEqual([]);
    expect(start().settings.isOn).toBe(false);
  });

  it('still plays where the browser blocks storage', () => {
    const sound = start(null);
    sound.set({ music: 0.2 });

    expect(sound.settings.music).toBe(0.2);
  });

  it('is quiet while the page is out of sight', () => {
    const sound = start();
    sound.away(true);
    expect(isMuted).toBe(true);

    sound.away(false);
    expect(isMuted).toBe(false);
  });
});
