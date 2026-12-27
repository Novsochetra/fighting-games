import { randomBetween } from '../../../lib/math.js';
import { bed, bubble, drop, swells } from './beds.js';
import { frogs, insects } from './creatures.js';

function scatter(track, { perSecond, play, ...sound }) {
  const seconds = track.samples.length / track.sampleRate;
  for (let i = 0; i < Math.round(seconds * perSecond); i++) {
    play(track, { ...sound, at: Math.random() * (seconds - 0.15) });
  }
}

function patter(track) {
  bed(track, { low: 2600, high: 8000, level: 0.17, swell: swells(0.3, [0.21, 0.37]) });
  scatter(track, { play: drop, perSecond: 60, low: 2000, high: 6200, level: 0.3 });
  scatter(track, { play: drop, perSecond: 9, low: 650, high: 1400, level: 0.16 });
}

function downpour(track) {
  const swell = swells(0.25, [0.17, 0.29, 0.53]);
  bed(track, { low: 1300, high: 7000, level: 0.55, swell });
  bed(track, { low: 120, high: 700, level: 0.8, swell });
  scatter(track, { play: drop, perSecond: 90, low: 1800, high: 5600, level: 0.3 });
}

function stream(track) {
  bed(track, { low: 180, high: 520, level: 1.2, swell: swells(0.75, [0.41, 0.73, 1.27]) });
  bed(track, { low: 900, high: 1900, level: 0.35, swell: swells(0.9, [0.9, 1.7, 2.9]) });
  scatter(track, { play: bubble, perSecond: 7, low: 260, high: 720, level: 0.12 });
}

function hum(track) {
  bed(track, { low: 60, high: 130, level: 2, swell: swells(0.5, [0.11, 0.19]) });
  bed(track, { low: 170, high: 270, level: 0.6, swell: swells(0.8, [0.13, 0.23]) });
}

function gusts(track) {
  bed(track, { low: 140, high: 420, level: 1.2, swell: swells(0.8, [0.13, 0.27]) });
  bed(track, { low: 600, high: 1500, level: 0.3, swell: swells(0.95, [0.13, 0.4]) });
}

function breeze(track) {
  bed(track, { low: 110, high: 420, level: 1.5, swell: swells(0.8, [0.13, 0.31, 0.47]) });
  bed(track, { low: 620, high: 980, level: 0.5, swell: swells(1, [0.19, 0.43, 0.71]) });
  bed(track, { low: 3200, high: 7000, level: 0.12, swell: swells(1, [0.29, 0.53]) });
  scatter(track, { play: drop, perSecond: 14, low: 3800, high: 7200, level: 0.05 });
}

function clapsOver(seconds) {
  return Array.from({ length: 7 }, (_, i) => ({
    at: i ? randomBetween(0.3, seconds * 0.55) : 0.05,
    size: i ? randomBetween(0.25, 0.7) : 1,
  }));
}

function rollOf(claps, seconds) {
  return (time) => {
    const sum = claps
      .filter(({ at }) => time > at)
      .reduce((total, { at, size }) => {
        const age = time - at;

        return total + size * Math.min(1, age / 0.22) * Math.exp(-age * 1.9);
      }, 0);

    return sum * Math.min(1, Math.max(0, seconds - time) / 0.8);
  };
}

function thunder(track) {
  const seconds = track.samples.length / track.sampleRate;
  const roll = rollOf(clapsOver(seconds), seconds);
  bed(track, { low: 35, high: 150, level: 1, swell: roll });
  bed(track, { low: 130, high: 480, level: 0.3, swell: (time) => roll(time) * roll(time) * 0.5 });
}

// weather has little over 10 kHz, and half the samples cost a phone half the time and memory
const FULL = 22050;
const DULL = 11025;

export const PAINTS = {
  patter: { paint: patter, seconds: 6.3, rate: FULL },
  downpour: { paint: downpour, seconds: 5.1, rate: FULL },
  stream: { paint: stream, seconds: 6.7, rate: FULL },
  hum: { paint: hum, seconds: 7.9, rate: DULL },
  gusts: { paint: gusts, seconds: 8.3, rate: DULL },
  frogs: { paint: frogs, seconds: 7.1, rate: DULL },
  insects: { paint: insects, seconds: 5.3, rate: FULL },
  breeze: { paint: breeze, seconds: 8.3, rate: FULL },
  thunder: { paint: thunder, seconds: 5.5, rate: DULL, once: true },
};
