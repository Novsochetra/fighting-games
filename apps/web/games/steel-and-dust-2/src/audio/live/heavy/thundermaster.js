import { click, hiss, metal, thump } from '../layers.js';

// sparks jumping along the iron staff, closer together as they gather
const SPARKS = [0, 0.05, 0.085, 0.11, 0.13];

function heavyThundermasterCharge(live, start) {
  SPARKS.forEach((at, index) => {
    click(live, { start: start + at, volume: 0.02 + index * 0.004, frequency: 3400 + index * 500 });
  });

  const gathering = { type: 'bandpass', from: 700, to: 2600, resonance: 2 };
  hiss(live, { start, ...gathering, attack: 0.11, duration: 0.05, volume: 0.035 });
}

// the staff let go: thick iron through the air, a spark off its end and its low ring
function heavyThundermasterRelease(live, start) {
  const air = { type: 'bandpass', from: 1500, to: 320, resonance: 1.1 };
  hiss(live, { start, ...air, attack: 0.006, duration: 0.16, volume: 0.055 });
  click(live, { start: start + 0.02, volume: 0.04, frequency: 4600 });
  metal(live, {
    start: start + 0.03,
    frequencies: [310, 742, 1180],
    duration: 0.2,
    volume: 0.022,
  });
  thump(live, { start, from: 110, to: 46, duration: 0.12, volume: 0.07 });
}

export const THUNDERMASTER_HEAVY_SOUNDS = { heavyThundermasterCharge, heavyThundermasterRelease };
