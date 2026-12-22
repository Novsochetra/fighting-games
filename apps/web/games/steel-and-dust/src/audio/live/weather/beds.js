import { randomBetween } from '../../../lib/math.js';

const TURN = Math.PI * 2;
// a level that moves this slowly may step every so many samples without a sound
const BLOCK = 64;

// slow swells of unlike lengths, never quite in step, so a loop does not breathe on a beat
export function swells(depth, rates) {
  const waves = rates.map((rate) => ({ rate: rate * TURN, phase: Math.random() * TURN }));

  return (time) => {
    const sum = waves.reduce((total, { rate, phase }) => total + Math.sin(time * rate + phase), 0);

    return 1 - depth / 2 + (depth / 2) * (sum / waves.length);
  };
}

const poleAt = (frequency, sampleRate) => 1 - Math.exp((-TURN * frequency) / sampleRate);

// a bed of noise over the whole track between two pitches, its level following `swell`. These run
// over seconds of samples in one tick of play, so they are plain sums, not the bank's layers, which
// take a phone ten times as long
export function bed({ samples, sampleRate }, { low, high, level, swell }) {
  const smoothing = poleAt(high, sampleRate);
  const settling = poleAt(low, sampleRate);
  let first = 0;
  let second = 0;
  let floor = 0;

  for (let start = 0; start < samples.length; start += BLOCK) {
    const gain = level * swell(start / sampleRate);
    const end = Math.min(samples.length, start + BLOCK);
    for (let i = start; i < end; i++) {
      first += (Math.random() * 2 - 1 - first) * smoothing;
      second += (first - second) * smoothing;
      floor += (second - floor) * settling;
      samples[i] += (second - floor) * gain;
    }
  }
}

export function drop({ samples, sampleRate }, { at, low, high, level }) {
  const turn = (TURN * randomBetween(low, high)) / sampleRate;
  const ring = Math.exp(-1 / (sampleRate * randomBetween(0.0015, 0.005)));
  const from = Math.floor(at * sampleRate);
  const end = Math.min(samples.length, from + Math.ceil(sampleRate * 0.03));
  const carry = 2 * ring * Math.cos(turn);
  const damp = ring * ring;
  let last = level * randomBetween(0.2, 1);
  let before = 0;

  for (let i = from; i < end; i++) {
    const next = carry * last - damp * before;
    before = last;
    last = next;
    samples[i] += next;
  }
}

export function bubble({ samples, sampleRate }, { at, low, high, level }) {
  const seconds = randomBetween(0.05, 0.13);
  const count = Math.floor(seconds * sampleRate);
  const from = Math.floor(at * sampleRate);
  const slide = Math.pow(randomBetween(1.15, 1.6), 1 / count);
  const loud = level * randomBetween(0.2, 1);
  let step = (TURN * randomBetween(low, high)) / sampleRate;
  let phase = 0;

  for (let i = 0; i < count && from + i < samples.length; i++) {
    const age = i / count;
    phase += step;
    step *= slide;
    samples[from + i] += Math.sin(phase) * loud * Math.min(1, age * 12) * (1 - age) * (1 - age);
  }
}
