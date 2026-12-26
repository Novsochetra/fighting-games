import { click, crunch, hiss, thump } from './layers.js';
import { clang, hum, rattle, scrape, steam } from './false-naga-voice.js';
import { FALSE_NAGA_STATE_SOUNDS } from './false-naga-state-sounds.js';

// the bite: its neck winds back link by link, and its jaws shut
function falseNagaCoils(live, start) {
  rattle(live, { start, count: 9, every: 0.045, volume: 0.06 });
  hum(live, { start, from: 48, to: 110, duration: 0.5, volume: 0.2 });
}

function falseNagaSnaps(live, start) {
  hiss(live, {
    start,
    type: 'bandpass',
    from: 700,
    to: 2200,
    resonance: 1,
    attack: 0.03,
    duration: 0.05,
    volume: 0.14,
  });
  const shut = start + 0.04;
  click(live, { start: shut, volume: 0.2, frequency: 1700 });
  crunch(live, { start: shut, duration: 0.09, volume: 0.2, frequency: 1500 });
  thump(live, { start: shut, from: 170, to: 60, duration: 0.12, volume: 0.28 });
}

// the hot shots: the pool in its throat begins to boil, and each goes with a cough
function falseNagaHeats(live, start) {
  hum(live, { start, from: 40, to: 88, duration: 0.6, volume: 0.17 });
  const boils = { type: 'bandpass', from: 320, to: 1250, resonance: 3 };
  hiss(live, { start, ...boils, attack: 0.5, duration: 0.12, volume: 0.08 });
}

function falseNagaSpits(live, start) {
  thump(live, { start, from: 210, to: 70, duration: 0.13, volume: 0.26 });
  steam(live, { start, duration: 0.16, volume: 0.09, attack: 0.004 });
}

function falseNagaBursts(live, start) {
  thump(live, { start, from: 130, to: 44, duration: 0.18, volume: 0.24 });
  steam(live, { start: start + 0.02, duration: 0.42, volume: 0.08, attack: 0.01 });
}

// the tail: iron comes up over the stones behind it, whips down, and strikes them
function falseNagaRaises(live, start) {
  scrape(live, { start, from: 380, to: 1300, duration: 0.6, volume: 0.09 });
  hum(live, { start: start + 0.05, from: 38, to: 82, duration: 0.7, volume: 0.22 });
}

function falseNagaWhips(live, start) {
  const air = { type: 'bandpass', from: 420, to: 1900, resonance: 1.2 };
  hiss(live, { start, ...air, attack: 0.06, duration: 0.05, volume: 0.2 });
}

function falseNagaStrikes(live, start) {
  thump(live, { start, from: 150, to: 34, duration: 0.4, volume: 0.42 });
  clang(live, { start, low: 170, duration: 0.24, volume: 0.09 });
  crunch(live, { start, duration: 0.14, volume: 0.16, frequency: 900 });
  scrape(live, { start: start + 0.03, from: 2300, to: 900, duration: 0.22, volume: 0.07 });
}

// its hood calls: three dry ticks of a switch, and what it called answers from under the water
function falseNagaSignals(live, start) {
  for (const at of [0, 0.13, 0.26]) {
    click(live, { start: start + at, volume: 0.13, frequency: 2100 });
    hiss(live, {
      start: start + at,
      type: 'bandpass',
      from: 1350,
      to: 1250,
      resonance: 12,
      attack: 0.004,
      duration: 0.06,
      volume: 0.12,
    });
  }
}

function falseNagaDrones(live, start) {
  const wings = { type: 'bandpass', from: 190, to: 430, resonance: 6 };
  hiss(live, { start, ...wings, attack: 0.5, duration: 0.5, volume: 0.13 });
}

// it circles right under the stones before it leaps
function falseNagaNears(live, start) {
  hum(live, { start, from: 30, to: 64, duration: 0.55, volume: 0.26 });
}

function falseNagaPressure(live, start) {
  const pressed = { type: 'bandpass', from: 600, to: 3400, resonance: 2.2 };
  hiss(live, { start, ...pressed, attack: 0.46, duration: 0.05, volume: 0.13 });
}

function falseNagaVentsBlow(live, start) {
  thump(live, { start, from: 140, to: 40, duration: 0.24, volume: 0.32 });
  steam(live, { start, duration: 0.7, volume: 0.17, attack: 0.005 });
}

function falseNagaOverloads(live, start) {
  hum(live, { start, from: 32, to: 126, duration: 1.1, volume: 0.27 });
  rattle(live, { start: start + 0.2, count: 14, every: 0.06, volume: 0.05 });
}

export const FALSE_NAGA_SOUNDS = {
  ...FALSE_NAGA_STATE_SOUNDS,
  falseNagaCoils,
  falseNagaSnaps,
  falseNagaHeats,
  falseNagaSpits,
  falseNagaBursts,
  falseNagaRaises,
  falseNagaWhips,
  falseNagaStrikes,
  falseNagaSignals,
  falseNagaDrones,
  falseNagaNears,
  falseNagaPressure,
  falseNagaVentsBlow,
  falseNagaOverloads,
};
