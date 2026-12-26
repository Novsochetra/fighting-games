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
    this.sounding = new Map();
    this.played = [];
    this.ends = new Map();
    this.rates = new Map();
    made.push(this);
  }

  play(what) {
    if (typeof what === 'number') {
      this.sounding.set(what, 0);
      return what;
    }

    this.played.push(what);
    this.sounding.set(this.played.length, 0);

    return this.played.length;
  }

  volume(level, id) {
    this.sounding.set(id, level);
  }

  rate(rate, id) {
    this.rates.set(id, rate);
  }

  pause(id) {
    this.sounding.delete(id);
  }

  once(event, ended, id) {
    this.ends.set(id, () => {
      this.sounding.delete(id);
      ended();
    });
  }

  stop(id) {
    this.sounding.delete(id);
  }

  unload() {
    this.isUnloaded = true;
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

const STORY = { mode: 'cosmic', isStory: true, isPlaying: true };

describe('the story of the beginning', () => {
  it('plays the music and the voice of a scene together', () => {
    const sound = start();
    sound.tell('bang', { isSpoken: true });
    hearFor(sound, STORY, 1);

    expect(file('scenes').played).toEqual(['bang']);
    expect(file('narrator').played).toEqual(['bang']);
    expect(file('before-stars').sounding.size).toBe(1);
  });

  it('lets the narrator say one line at a time, over music that rings out', () => {
    const sound = start();
    sound.tell('bang', { isSpoken: true });
    hearFor(sound, STORY, 1);
    sound.tell('dark', { isSpoken: true });
    hearFor(sound, STORY, 2);

    expect([...file('narrator').sounding.keys()]).toEqual([2]);
    expect(file('scenes').sounding.size).toBe(2);
  });

  it('waits while time is paused, and goes on after', () => {
    const sound = start();
    sound.tell('dark', { isSpoken: true });
    hearFor(sound, STORY, 1);
    hearFor(sound, { ...STORY, isPlaying: false }, 1);
    expect(file('narrator').sounding.size).toBe(0);

    hearFor(sound, STORY, 1);
    expect(file('narrator').sounding.size).toBe(1);
    expect(file('narrator').played).toEqual(['dark']);
  });

  it('waits for a player who looks at another page', () => {
    const sound = start();
    sound.tell('dark', { isSpoken: true });
    hearFor(sound, STORY, 1);
    sound.away(true);
    expect(file('narrator').sounding.size).toBe(0);

    sound.away(false);
    hearFor(sound, STORY, 1);
    expect(file('narrator').sounding.size).toBe(1);
  });

  it('has no ring of a message while the narrator speaks', () => {
    const sound = start();
    sound.tell('worlds', { isSpoken: true });
    sound.moment('sea');
    expect(file('cues').played).toEqual([]);

    file('narrator').ends.get(1)();
    hearFor(sound, STORY, 0.1);
    sound.moment('sea');
    expect(file('cues').played).toEqual(['splashIn']);
  });

  it('ends as the player goes somewhere else, and lets go of its files', () => {
    const sound = start();
    sound.tell('stars', { isSpoken: true });
    hearFor(sound, STORY, 1);
    hearFor(sound, GROUND, 8);

    expect(file('narrator').sounding.size).toBe(0);
    expect(file('scenes').isUnloaded).toBe(true);
  });

  it('has no words for a star visited later', () => {
    const sound = start();
    sound.tell('dust', { isSpoken: false });

    expect(file('narrator').played).toEqual([]);
    expect(file('scenes').played).toEqual(['dust']);
  });
});

const SHIP = { mode: 'ship', drive: 0.12, rush: 0, lift: 0, isShipShown: true };

describe('the sound of the ship', () => {
  it('loads as the player boards, and wakes', () => {
    const sound = start();
    hearFor(sound, { mode: 'orbit' }, 1);
    expect(file('ship')).toBeUndefined();

    hearFor(sound, SHIP, 1);
    expect(file('ship').played).toEqual(['wake', 'idle', 'burn']);
  });

  it('kicks and winds up its pitch as the throttle opens', () => {
    const sound = start();
    hearFor(sound, SHIP, 1);
    const burn = file('ship').played.indexOf('burn') + 1;
    const coasting = { level: file('ship').sounding.get(burn), rate: file('ship').rates.get(burn) };
    hearFor(sound, { ...SHIP, drive: 0.8 }, 2);

    expect(file('ship').played).toContain('surge');
    expect(file('ship').sounding.get(burn)).toBeGreaterThan(coasting.level);
    expect(file('ship').rates.get(burn)).toBeGreaterThan(coasting.rate);
  });

  it('lets a jet end that has all but died away', () => {
    const sound = start();
    hearFor(sound, { ...SHIP, lift: 1 }, 1);
    const jet = file('ship').played.indexOf('hover') + 1;
    expect(file('ship').sounding.has(jet)).toBe(true);

    hearFor(sound, { ...SHIP, lift: 0.0001 }, 2);
    expect(file('ship').sounding.has(jet)).toBe(false);
  });

  it('stops as the player leaves it, and starts anew the next time', () => {
    const sound = start();
    hearFor(sound, SHIP, 1);
    hearFor(sound, { mode: 'orbit' }, 3);
    expect(file('ship').sounding.size).toBe(0);

    hearFor(sound, SHIP, 1);
    const idles = file('ship').played.filter((name) => name === 'idle');
    expect(idles).toHaveLength(2);
  });
});

describe('the sound of the game', () => {
  it('loads a song only when its place is reached', () => {
    const sound = start();
    expect(file('drift')).toBeUndefined();

    hearFor(sound, { mode: 'orbit' }, 1);

    expect(file('drift')).toBeTruthy();
    expect(file('first-steps')).toBeUndefined();
  });

  it('fades from one song to the next, and stops the one it left', () => {
    const sound = start();
    hearFor(sound, { mode: 'orbit' }, 6);
    hearFor(sound, GROUND, 0.5);

    expect(file('drift').sounding.size).toBe(1);
    expect(file('first-steps').sounding.size).toBe(1);

    hearFor(sound, GROUND, 9);

    expect(file('drift').sounding.size).toBe(0);
    expect([...file('first-steps').sounding.values()]).toEqual([sound.settings().music]);
  });

  it('goes on with a song it paused, and does not start it twice', () => {
    const sound = start();
    hearFor(sound, { mode: 'orbit' }, 6);
    hearFor(sound, GROUND, 9);
    hearFor(sound, { mode: 'orbit' }, 6);

    expect(file('drift').played).toEqual(['whole']);
    expect(file('drift').sounding.size).toBe(1);
  });

  it('is quiet when turned off, plays no cue, and remembers it', () => {
    const sound = start();
    sound.set({ isOn: false });
    sound.cue('press');

    expect(isMuted).toBe(true);
    expect(file('cues').played).toEqual([]);
    expect(start().settings().isOn).toBe(false);
  });

  it('still plays where the browser blocks storage', () => {
    const sound = start(null);
    sound.set({ music: 0.2 });

    expect(sound.settings().music).toBe(0.2);
  });

  it('is quiet while the page is out of sight', () => {
    const sound = start();
    sound.away(true);
    expect(isMuted).toBe(true);

    sound.away(false);
    expect(isMuted).toBe(false);
  });
});
