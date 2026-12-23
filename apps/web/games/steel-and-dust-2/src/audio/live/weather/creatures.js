import { randomBetween } from '../../../lib/math.js';

const TURN = Math.PI * 2;
// a level that moves this slowly may step every so many samples without a sound
const BLOCK = 8;

const beatOf = (beats, time) =>
  beats ? Math.pow(Math.abs(Math.sin(Math.PI * beats * time)), 3) : 1;

// a throat: a tone from one pitch to another, broken into `beats` a second (a frog's rattle, a
// gecko's bark), swelling in and dying off. `rough` adds its overtones, worked out from the one sine:
// a road's frogs are hundreds of these, and a sine for each overtone would cost a phone a frame
export function voice({ samples, sampleRate }, { at, from, to, seconds, level, beats, rough = 0 }) {
  const first = Math.floor(at * sampleRate);
  const count = Math.min(samples.length - first, Math.floor(seconds * sampleRate));
  const slide = Math.pow(to / from, 1 / count);
  let turn = (TURN * from) / sampleRate;
  let phase = 0;

  for (let start = 0; start < count; start += BLOCK) {
    const age = start / count;
    const swell = Math.min(1, age * 9) * Math.min(1, (1 - age) * 4);
    const gain = level * swell * beatOf(beats, start / sampleRate);
    for (let i = start; i < Math.min(count, start + BLOCK); i++) {
      phase += turn;
      turn *= slide;
      const sine = Math.sin(phase);
      const square = sine * sine;
      const overtones = 2 * square - 1 + 0.6 * sine * (3 - 4 * square);
      samples[first + i] += (sine + rough * overtones) * gain;
    }
  }
}

function frog(track, seconds) {
  const pitch = randomBetween(420, 980);
  const every = randomBetween(0.5, 1.1);
  const level = randomBetween(0.25, 1);
  const beats = randomBetween(16, 34);
  for (
    let at = randomBetween(0, every);
    at < seconds - 0.4;
    at += every * randomBetween(0.9, 1.15)
  ) {
    const croak = { from: pitch, to: pitch * 1.12, seconds: randomBetween(0.16, 0.34) };
    voice(track, { ...croak, at, level, beats, rough: 0.5 });
  }
}

export function frogs(track) {
  const seconds = track.samples.length / track.sampleRate;
  Array.from({ length: 11 }).forEach(() => frog(track, seconds));
}

function cricket(track, seconds) {
  const pitch = randomBetween(3700, 5200);
  const every = randomBetween(0.32, 0.6);
  const level = randomBetween(0.3, 1);
  for (let at = randomBetween(0, every); at < seconds - 0.2; at += every) {
    voice(track, { at, from: pitch, to: pitch, seconds: 0.13, level, beats: 23 });
  }
}

export function insects(track) {
  const seconds = track.samples.length / track.sampleRate;
  Array.from({ length: 9 }).forEach(() => cricket(track, seconds));
}
