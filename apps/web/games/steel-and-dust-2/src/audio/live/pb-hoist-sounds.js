import { flutter, squeak } from './bat-sounds.js';
import { click, hiss, metal, thump } from './layers.js';
import { longHiss } from './long-hiss.js';
import { envelopeGain, oscillator } from './nodes.js';
import { groan } from './groan.js';

// the chain over its wheel, one link: two small irons knocking
function link(live, start, volume) {
  metal(live, { start, frequencies: [880, 1397, 2210], duration: 0.07, volume });
  click(live, { start, volume, frequency: 3200 });
}

// the hoist takes their weight: the chain snaps tight and the timbers complain
function hoistStart(live, start) {
  metal(live, { start, frequencies: [233, 354, 541], duration: 0.3, volume: 0.042 });
  thump(live, { start, from: 130, to: 68, duration: 0.2, volume: 0.13 });
  [0.12, 0.2, 0.27].forEach((at) => link(live, start + at, 0.03));
  groan(live, { start: start + 0.1, from: 118, to: 96, duration: 0.5, volume: 0.025 });
}

function hoistChain(live, start) {
  link(live, start, 0.022);
  link(live, start + 0.085, 0.016);
}

// the rope round its drum
function hoistCreak(live, start) {
  groan(live, { start, from: 164, to: 128, duration: 0.34, volume: 0.018 });
  [0.04, 0.11, 0.21].forEach((at, i) => {
    click(live, { start: start + at, volume: 0.019, frequency: 1300 - i * 130 });
  });
}

// the counterweight coming down past them: it is heard coming, goes by and is gone below
function weightPass(live, start) {
  const coming = { type: 'bandpass', from: 220, to: 1050, resonance: 1.1 };
  longHiss(live, { start, ...coming, attack: 0.46, duration: 0.14, volume: 0.19 });
  const going = { type: 'bandpass', from: 1000, to: 230, resonance: 1.1 };
  longHiss(live, { start: start + 0.48, ...going, attack: 0.03, duration: 0.55, volume: 0.16 });
  groan(live, { start: start + 0.1, from: 74, to: 46, duration: 0.9, volume: 0.035 });
}

// hundreds of wings close by, where nothing can be seen
function darkWings(live, start) {
  const rush = { type: 'bandpass', from: 480, to: 820, resonance: 0.6 };
  longHiss(live, { start, ...rush, attack: 0.4, duration: 0.85, volume: 0.14 });
  for (let i = 0; i < 16; i++) {
    const at = start + 0.06 + i * 0.07 + ((i * 7) % 5) * 0.009;
    flutter(live, {
      start: at,
      volume: 0.04 + (i % 3) * 0.013,
      frequency: 540 + ((i * 211) % 620),
    });
  }

  [0.28, 0.66, 0.97].forEach((at, i) => {
    squeak(live, { start: start + at, frequency: 4900 + ((i * 1231) % 2800), volume: 0.01 });
  });
}

// one of the great ones, near enough to feel its wing
function greatWing(live, start) {
  thump(live, { start, from: 98, to: 42, duration: 0.24, volume: 0.1 });
  const sail = { type: 'lowpass', from: 760, to: 180, resonance: 0.7 };
  longHiss(live, { start, ...sail, attack: 0.07, duration: 0.3, volume: 0.1 });
}

function held(live, { start, frequency, volume }) {
  const destination = envelopeGain(live, {
    destination: live.chain.effectsBus,
    start,
    attack: 1,
    peak: volume,
    decay: 2.4,
  });

  oscillator(live, { wave: 'sine', from: frequency, start, duration: 3.4, destination });
}

function cricket(live, start) {
  [0, 0.045, 0.09, 0.135].forEach((at) => {
    squeak(live, { start: start + at, frequency: 4600, volume: 0.007 });
  });
}

// over the rim into the evening: a soft open chord, a little air, crickets far out on the plain
function eveningCalm(live, start) {
  held(live, { start, frequency: 196, volume: 0.032 });
  held(live, { start: start + 0.15, frequency: 293.7, volume: 0.022 });
  held(live, { start: start + 0.35, frequency: 493.9, volume: 0.011 });
  const air = { type: 'lowpass', from: 560, to: 300, resonance: 0.6 };
  longHiss(live, { start, ...air, attack: 1.2, duration: 2.2, volume: 0.03 });
  [1.2, 2.1, 2.75].forEach((at) => cricket(live, start + at));
}

// the deck comes to rest in the paving and the chain goes slack
function hoistStop(live, start) {
  thump(live, { start, from: 150, to: 62, duration: 0.24, volume: 0.13 });
  metal(live, { start, frequencies: [196, 311, 466], duration: 0.28, volume: 0.04 });
  link(live, start + 0.14, 0.018);
  link(live, start + 0.27, 0.01);
}

// the tub's rope parting under a blow, and the full wooden tub lurching off it
function tubCut(live, start) {
  click(live, { start, volume: 0.11, frequency: 2800 });
  groan(live, { start, from: 430, to: 96, duration: 0.14, volume: 0.05 });
  thump(live, { start: start + 0.03, from: 210, to: 105, duration: 0.16, volume: 0.18 });
  const fibres = { type: 'bandpass', from: 1900, to: 700, resonance: 1.3 };
  hiss(live, { start, ...fibres, attack: 0.005, duration: 0.14, volume: 0.08 });
}

export const PB_HOIST_SOUNDS = {
  hoistStart,
  hoistChain,
  hoistCreak,
  weightPass,
  darkWings,
  greatWing,
  eveningCalm,
  hoistStop,
  tubCut,
};
