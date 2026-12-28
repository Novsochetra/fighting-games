import { hashInt, lerp } from '../../../lib/math.js';
import { colorAt, colorsAt } from './by-phase.js';
import { coronaReach, CORONA_FRAMES, crownTones } from './corona-shape.js';
import { bakeRuns, toneRuns } from './pixel-runs.js';
import { sunTone } from './sun-shape.js';
import { biteOf } from './sun-phase.js';

// one picture for so small a step of the bite that no step is seen
const STEPS = 160;

// a picture is made again only when what it shows has changed, each kind keeping the last one it made
export function bakedOnce(eclipse, kind, { key, make }) {
  const kept = eclipse.baked.get(kind);
  if (kept?.key === key) {
    return kept.picture;
  }

  const picture = make();
  eclipse.baked.set(kind, { key, picture });

  return picture;
}

export const phaseStep = (phase) => Math.round(phase * STEPS) / STEPS;

// the glow's rings, [how far past the disc in radii, cover], drawn in as the light goes; pairs of rows
// end unevenly, as light does in thin haze
const GLOW = [
  [0.28, 0.74],
  [0.75, 0.42],
  [1.55, 0.22],
  [2.8, 0.1],
];
const GLOW_LEFT = 0.35;
// a whole sun stands in a bright sky, where a strong glow would only wash it out
const GLOW_BY_DAY = 0.62;

function glowTone(x, y, { radius, spread }) {
  const uneven = (hashInt(y >> 1) % 5) - 2;
  const far = Math.hypot(x, y) + (Math.abs(x) > Math.abs(y) ? uneven * 0.9 : 0);
  const ring = GLOW.findIndex(([past]) => far <= radius * (1 + past * spread));

  return ring < 0 ? null : ring;
}

function bakeGlow(eclipse, { radius, phase, colors }) {
  const spread = lerp(1, GLOW_LEFT, biteOf(phase));
  const reach = Math.ceil(radius * (1 + 2.8 * spread)) + 3;
  const color = colorAt(colors.glow, phase);
  const strength = Math.min(1, GLOW_BY_DAY + biteOf(phase));

  return bakeRuns(
    eclipse.createCanvas,
    toneRuns(reach, (x, y) => glowTone(x, y, { radius, spread })),
    {
      reach,
      tones: GLOW.map(([, cover]) => [color, cover * strength]),
    },
  );
}

export const glowPicture = (eclipse, look) =>
  bakedOnce(eclipse, 'glow', { key: look.phase, make: () => bakeGlow(eclipse, look) });

export function sunPicture(eclipse, { radius, phase, colors }) {
  const reach = radius + 2;
  const runs = () => toneRuns(reach, (x, y) => sunTone(x, y, { radius, phase }));
  const tones = colorsAt(colors.sun, phase).map((color) => [color]);

  return bakedOnce(eclipse, 'sun', {
    key: phase,
    make: () => bakeRuns(eclipse.createCanvas, runs(), { reach, tones }),
  });
}

const CORONA_COVER = [1, 0.9, 0.7, 0.42];

// how far a stroke of light stretches the rays, in so few steps that each keeps a picture of its own
const FLARE = 0.45;
const FLARE_STEPS = 6;
export const flareStep = (swell) => 1 + (Math.round(swell * FLARE_STEPS) / FLARE_STEPS) * FLARE;

const crownKind = ({ frame, flare }) => (flare > 1 ? `flare-${flare}` : `corona-${frame}`);

export function coronaPicture(eclipse, { radius, frame, flare = 1, colors }) {
  const look = { radius, frame: flare > 1 ? 0 : frame % CORONA_FRAMES, flare };
  const reach = coronaReach(radius, flare);
  const tones = colors.corona.map((color, i) => [color, CORONA_COVER[i]]);

  return bakedOnce(eclipse, crownKind(look), {
    key: radius,
    make: () => bakeRuns(eclipse.createCanvas, toneRuns(reach, crownTones(look)), { reach, tones }),
  });
}

const CROWNS = [
  ...Array.from({ length: CORONA_FRAMES }, (_, frame) => ({ frame, flare: 1 })),
  ...Array.from({ length: FLARE_STEPS }, (_, i) => ({
    frame: 0,
    flare: flareStep((i + 1) / FLARE_STEPS),
  })),
];

// makes the next of the crown's pictures ahead of its hour, so none is made in the middle of the fight
export function warmCrown(eclipse, { radius, colors }) {
  const next = CROWNS.find((crown) => !eclipse.baked.has(crownKind(crown)));
  if (next) {
    coronaPicture(eclipse, { ...next, radius, colors });
  }
}
