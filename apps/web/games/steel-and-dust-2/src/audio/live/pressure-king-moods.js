import { groan } from './groan.js';
import { click, metal, thump } from './layers.js';
import { air, clatter, crackle, servo, stomp, thunder, valve } from './pressure-king-layers.js';

// his coming, the flood and his end
const kingThunder = (live, start) => thunder(live, start, 0.2);

const kingLamp = (live, start) => {
  thump(live, { start, from: 86, to: 58, duration: 0.3, volume: 0.12 });
  click(live, { start, volume: 0.06, frequency: 1600 });
  air(live, { start, from: 150, to: 260, attack: 0.2, duration: 0.5, volume: 0.07 });
};

const kingEyes = (live, start) => {
  click(live, { start, volume: 0.07, frequency: 2600 });
  servo(live, start, { from: 210, to: 260, duration: 0.14, volume: 0.02 });
};

const kingClamp = (live, start) => {
  metal(live, { start, frequencies: [151, 236, 377], duration: 0.5, volume: 0.1 });
  thump(live, { start, from: 220, to: 70, duration: 0.14, volume: 0.13 });
  valve(live, start + 0.03, { duration: 0.3, volume: 0.05 });
};

const kingStands = (live, start) => {
  servo(live, start, { from: 42, to: 96, duration: 0.7, volume: 0.06 });
  clatter(live, start + 0.1, { count: 6, every: 0.09, volume: 0.025 });
  stomp(live, start + 0.27, { deep: 30, volume: 0.16 });
};

// no throat: a horn of air through pipes, and the whole hull humming under it
const kingRoars = (live, start) => {
  groan(live, { start, from: 61, to: 88, duration: 1.1, volume: 0.08 });
  groan(live, { start: start + 0.03, from: 92, to: 66, duration: 1, volume: 0.05 });
  air(live, { start, from: 320, to: 1100, attack: 0.25, duration: 0.8, volume: 0.17 });
  thump(live, { start, from: 84, to: 29, duration: 0.8, volume: 0.14 });
};

const kingMoss = (live, start) =>
  air(live, { start, from: 900, to: 300, attack: 0.01, duration: 0.12, volume: 0.06 });

const kingPlate = (live, start) => clatter(live, start, { count: 2, every: 0.07, volume: 0.05 });

const kingWhitens = (live, start) => {
  groan(live, { start, from: 110, to: 176, duration: 0.9, volume: 0.045 });
  air(live, { start, from: 500, to: 3000, attack: 0.6, duration: 0.4, volume: 0.09 });
};

const kingWater = (live, start) => {
  air(live, { start, from: 180, to: 520, attack: 0.5, duration: 1.1, volume: 0.2 });
  air(live, { start: start + 0.2, from: 1400, to: 800, attack: 0.5, duration: 0.9, volume: 0.06 });
};

const kingCrackles = (live, start) => {
  crackle(live, start, { count: 26, lasts: 1, volume: 0.08 });
  groan(live, { start, from: 100, to: 200, duration: 1, volume: 0.022 });
};

const kingStops = (live, start) => {
  groan(live, { start, from: 170, to: 34, duration: 1.2, volume: 0.07 });
  crackle(live, start, { count: 12, lasts: 0.5, volume: 0.08 });
};

const kingBreaks = (live, start) => {
  thump(live, { start, from: 190, to: 52, duration: 0.2, volume: 0.13 });
  crackle(live, start, { count: 5, lasts: 0.1, volume: 0.09 });
};

const kingSits = (live, start) => {
  stomp(live, start, { deep: 23, volume: 0.22 });
  clatter(live, start + 0.14, { count: 8, every: 0.08, volume: 0.04 });
  valve(live, start + 0.2, { duration: 0.9, volume: 0.05 });
};

// the small one: bare feet, a thin voice made of air, and his bubble
const kingPeeks = (live, start) =>
  servo(live, start, { from: 330, to: 420, duration: 0.14, volume: 0.02 });

const kingHops = (live, start) =>
  thump(live, { start, from: 260, to: 150, duration: 0.1, volume: 0.07 });

function kingRuns(live, start) {
  for (let i = 0; i < 6; i++) {
    thump(live, { start: start + i * 0.085, from: 310, to: 190, duration: 0.05, volume: 0.05 });
  }
}

function kingScolds(live, start) {
  for (let i = 0; i < 3; i++) {
    const from = 430 + ((i * 2) % 3) * 70;
    groan(live, { start: start + i * 0.1, from, to: from * 0.72, duration: 0.09, volume: 0.03 });
  }
}

const kingBubble = (live, start) => {
  thump(live, { start, from: 150, to: 320, duration: 0.2, volume: 0.1 });
  metal(live, { start, frequencies: [504, 767], duration: 0.3, volume: 0.03 });
};

const kingFliesOff = (live, start) => {
  air(live, { start, from: 260, to: 1500, attack: 0.5, duration: 0.9, volume: 0.1 });
  groan(live, { start, from: 120, to: 310, duration: 1.3, volume: 0.03 });
};

export const PRESSURE_KING_MOODS = {
  ...{ kingThunder, kingLamp, kingEyes, kingClamp, kingStands, kingRoars, kingMoss, kingPlate },
  ...{ kingWhitens, kingWater, kingCrackles, kingStops, kingBreaks, kingSits, kingPeeks },
  ...{ kingHops, kingRuns, kingScolds, kingBubble, kingFliesOff },
};
