import { glass } from './glass.js';
import { click, crunch, metal, thump } from './layers.js';
import { longHiss } from './long-hiss.js';

// dry stone and thin glass: all of it short, and nothing that rings on like a struck instrument
const UNEVEN = [1, 1.47, 2.31];

export const clink = (live, { start, pitch, duration = 0.16, volume }) =>
  metal(live, { start, frequencies: UNEVEN.map((share) => pitch * share), duration, volume });

export const air = (live, { start, from, to, attack, duration, volume }) =>
  longHiss(live, { start, type: 'bandpass', from, to, resonance: 2.2, attack, duration, volume });

// light in the air: a high thin voice that leans up or down, with a breath of the same height in it
export function ray(live, { start, from, to, swell, duration, volume }) {
  glass(live, { start, from, to, swell, duration, volume });
  air(live, { start, from: from * 2, to: to * 2, attack: swell, duration, volume: volume * 2.4 });
}

export function splinters(live, start, { count, every, pitch, volume }) {
  for (let i = 0; i < count; i++) {
    const at = start + i * every + ((i * 7) % 5) * 0.008;
    const share = 1 - i / (count * 1.4);
    clink(live, {
      ...{ start: at, pitch: pitch * (1 + ((i * 37) % 50) / 60), duration: 0.09 },
      volume: volume * share,
    });
    click(live, { start: at, volume: volume * share, frequency: 5200 });
  }
}

// he is light for his height: his feet click on stone, and only a fall of his is heavy
export function foot(live, start, { deep, volume }) {
  thump(live, { start, from: 190, to: deep, duration: 0.16, volume });
  crunch(live, { start, duration: 0.09, volume: volume * 0.6, frequency: 1500 });
  click(live, { start, volume: volume * 0.5, frequency: 3400 });
}
