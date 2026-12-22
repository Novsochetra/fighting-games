const GROUND = 184;
// how far a halo reaches: a lantern's, and that of a small flame
const HALO = 23;
const SMALL_HALO = 13;
// the ferry's lamp, counted from its deck's left end, and its flame's row
export const FERRY_LAMP = { x: 48, y: 147 };

// how far the camera has gone, over the zone, as the storm comes on her: what her lamp does not light goes
// down then (`dusk` of the ferry in `boats.js`, which counts by her own way) and what it does carries
export const STORM_ON_HER = [130, 560];

const playing = (name, count = 4) =>
  Array.from({ length: count }, (_, frame) => `${name}-${frame}`);

const mirrored = ({ x, y, alpha = 0.8, aboard = false }) => ({
  kind: 'loops',
  plane: 'front',
  loops: [{ frames: playing('canal-streak'), x, y, aboard, period: 9, blend: 'lighter', alpha }],
});

// the near stage's lamp by its rope post and the far stage's oil lamp: the halo carries through the
// rain and warms whoever stands in it, the pool lies on the boards; and the room's light the
// landing's open door throws onto the boards before it
const STAGE_LAMPS = [
  { x: 74, y: 149 },
  { x: 1186, y: 163 },
  // hung from the mooring frame, over the cat
  { x: 1124, y: 147 },
];
// the lookout's little lamp of clay on the old gate's kerb
const GATE_LAMP = { x: 520, y: 116, kerb: 120 };
// and the lantern over the last boards past the gate, in the thick of the storm: neither of them as
// bright as the ferry's
export const STUB_LAMP = { x: 718, y: 134, kerb: 152 };
const halo = ({ x, y }, i) => ({
  name: 'halo-lamp',
  x,
  y: y - HALO,
  alpha: 0.42,
  flicker: 0.12 + i * 0.06,
});
const HALOS = [
  ...STAGE_LAMPS.map(halo),
  { ...halo(STUB_LAMP, 4), alpha: 0.26 },
  { name: 'halo-candle', x: GATE_LAMP.x, y: GATE_LAMP.y - SMALL_HALO, alpha: 0.6, flicker: 0.3 },
];
// the light on the boards lies over whoever stands in it; those that swing have theirs with them
// (`CANAL_SWINGS`)
const POOLS = [
  { x: 1186, y: GROUND, alpha: 0.46 },
  { x: 1124, y: GROUND, alpha: 0.56 },
  { x: 1138, y: GROUND, alpha: 0.36 },
  { x: GATE_LAMP.x, y: GATE_LAMP.kerb, alpha: 0.24 },
  { x: STUB_LAMP.x, y: STUB_LAMP.kerb, alpha: 0.3 },
].map(({ y, ...light }) => ({ name: 'pool-lamp', ...light, y: y - 5, flicker: 0.12 }));

const aboard = (frames, { y, ...light }) => ({
  frames,
  x: FERRY_LAMP.x,
  y,
  aboard: true,
  period: 9,
  blend: 'lighter',
  ...light,
});
// her lamp's halo, and what it grows to in the dark: a far wider one, and a column of three bands on the water
const HER_LIGHT = {
  kind: 'loops',
  plane: 'front',
  loops: [
    aboard(['halo-lamp'], { y: FERRY_LAMP.y - HALO, alpha: 0.32 }),
    aboard(['canal-halo-storm'], { y: FERRY_LAMP.y - 46, alpha: 0.5, comesOn: STORM_ON_HER }),
    aboard(playing('canal-column'), { y: 200, alpha: 0.6, comesOn: STORM_ON_HER }),
  ],
};

// the rain that falls through a lamp's light is warm there; its drops fall as the storm's do
const LIT_RAIN = playing('canal-lit-rain');
const litRain = ({ x, y, comesOn, alpha, isAboard = false }) => ({
  frames: LIT_RAIN,
  x,
  y: y - 28,
  period: 3,
  comesOn,
  alpha,
  aboard: isAboard,
});
const RAIN_IN_LIGHT = {
  kind: 'loops',
  plane: 'front',
  loops: [
    litRain({ ...FERRY_LAMP, comesOn: [130, 420], alpha: 0.8, isAboard: true }),
    litRain({ x: 1186, y: 163, comesOn: [130, 420], alpha: 0.55 }),
    litRain({ ...STUB_LAMP, comesOn: [130, 420], alpha: 0.5 }),
  ],
};

export const LAMP_SPRITES = [
  ...LIT_RAIN,
  ...playing('canal-streak'),
  ...playing('canal-column'),
  'canal-halo-storm',
];

export const CANAL_LAMPS = [
  { kind: 'lightSprites', plane: 'front', lights: POOLS },
  { kind: 'lightSprites', plane: 'front', lights: HALOS },
  HER_LIGHT,
  RAIN_IN_LIGHT,
  mirrored({ x: 74, y: 198 }),
  mirrored({ x: 1186, y: 198 }),
  mirrored({ x: STUB_LAMP.x, y: 199, alpha: 0.45 }),
  mirrored({ x: FERRY_LAMP.x, y: 201, aboard: true, alpha: 0.5 }),
];
