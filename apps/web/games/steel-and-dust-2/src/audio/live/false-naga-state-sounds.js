import { click, crunch, hiss, thump } from './layers.js';
import { clang, hum, rattle, scrape, steam } from './false-naga-voice.js';

const PLATES = { type: 'bandpass', from: 1500, to: 620, resonance: 5 };

function falseNagaRises(live, start) {
  hum(live, { start, from: 34, to: 52, duration: 0.7, volume: 0.24 });
}

// its eye comes on: a relay falls shut, and the hum starts up
function falseNagaWakes(live, start) {
  click(live, { start, volume: 0.14, frequency: 900 });
  thump(live, { start, from: 120, to: 60, duration: 0.09, volume: 0.2 });
  hum(live, { start: start + 0.05, from: 44, to: 74, duration: 0.6, volume: 0.2 });
}

// the blades of its hood snap open one after the other
function falseNagaOpens(live, start) {
  rattle(live, { start, count: 7, every: 0.022, volume: 0.11 });
  scrape(live, { start, duration: 0.18, volume: 0.1 });
  clang(live, { start: start + 0.15, low: 150, duration: 0.2, volume: 0.07 });
}

function falseNagaShuts(live, start) {
  rattle(live, { start, count: 5, every: 0.028, volume: 0.07 });
  thump(live, { start: start + 0.13, from: 110, to: 48, duration: 0.14, volume: 0.2 });
}

function falseNagaOverheats(live, start) {
  thump(live, { start, from: 100, to: 36, duration: 0.3, volume: 0.34 });
  clang(live, { start: start + 0.02, low: 130, duration: 0.16, volume: 0.05 });
  steam(live, { start: start + 0.06, duration: 0.9, volume: 0.11, attack: 0.05 });
}

function falseNagaSteam(live, start) {
  steam(live, { start, duration: 0.36, volume: 0.045, attack: 0.05 });
}

// a blow its shut plates turn aside: short and dull
function falseNagaPlate(live, start) {
  clang(live, { start, low: 240, duration: 0.06, volume: 0.06 });
  hiss(live, { start, ...PLATES, attack: 0.002, duration: 0.05, volume: 0.12 });
}

// and one that goes in between them as it rests
function falseNagaStruck(live, start) {
  crunch(live, { start, duration: 0.12, volume: 0.2, frequency: 1900 });
  thump(live, { start, from: 260, to: 80, duration: 0.14, volume: 0.24 });
  steam(live, { start: start + 0.02, duration: 0.26, volume: 0.07, attack: 0.004 });
}

function falseNagaJolts(live, start) {
  rattle(live, { start, count: 6, every: 0.017, volume: 0.14 });
  crunch(live, { start, duration: 0.2, volume: 0.22, frequency: 1300 });
  thump(live, { start, from: 180, to: 50, duration: 0.22, volume: 0.3 });
}

function falseNagaGoesOut(live, start) {
  click(live, { start, volume: 0.12, frequency: 800 });
  thump(live, { start, from: 84, to: 30, duration: 0.3, volume: 0.26 });
}

function falseNagaFalls(live, start) {
  thump(live, { start, from: 120, to: 26, duration: 0.7, volume: 0.46 });
  clang(live, { start, low: 120, duration: 0.3, volume: 0.08 });
  scrape(live, { start: start + 0.05, from: 1500, to: 500, duration: 0.4, volume: 0.09 });
}

function falseNagaSlides(live, start) {
  scrape(live, { start, from: 700, to: 260, duration: 0.8, volume: 0.09 });
}

// all the water it held back at once
function falseNagaFrees(live, start) {
  const wells = { type: 'lowpass', from: 240, to: 1700, resonance: 0.7 };
  hiss(live, { start, ...wells, attack: 0.8, duration: 1.3, volume: 0.2 });
}

// a slab let down on stone under the water: a low knock, its grit, and the water that runs off
function falseNagaStone(live, start) {
  thump(live, { start, from: 150, to: 58, duration: 0.2, volume: 0.34 });
  click(live, { start, volume: 0.1, frequency: 1500 });
  const grit = { type: 'bandpass', from: 700, to: 340, resonance: 1.1 };
  hiss(live, { start: start + 0.02, ...grit, attack: 0.01, duration: 0.26, volume: 0.09 });
}

export const FALSE_NAGA_STATE_SOUNDS = {
  falseNagaRises,
  falseNagaWakes,
  falseNagaOpens,
  falseNagaShuts,
  falseNagaOverheats,
  falseNagaSteam,
  falseNagaPlate,
  falseNagaStruck,
  falseNagaJolts,
  falseNagaGoesOut,
  falseNagaFalls,
  falseNagaSlides,
  falseNagaFrees,
  falseNagaStone,
};
