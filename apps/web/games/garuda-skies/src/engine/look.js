// What a world hands the shaders: its colours (each a vec3) and its numbers, by name. The shaders
// read them as WORDS_IN_CAPITALS, so one drawing program serves every world.
export const LOOK_COLORS = [
  'hazeSun',
  'hazeSide',
  'hazeAway',
  'skyLowSun',
  'skyLowAway',
  'skyMidSun',
  'skyMidAway',
  'skyTopSun',
  'skyTopAway',
  'sunGlow',
  'sunRim',
  'sunDisc',
  'streakSun',
  'streakAway',
  'bankShadeSun',
  'bankShadeAway',
  'bankLitSun',
  'bankLitAway',
  'sunlit',
  'shaded',
  'shadeGlow',
  'water0',
  'water1',
  'water2',
  'water3',
  'water4',
  'water5',
  'water6',
  'waterShadow',
  'glitter',
  'foam',
  'foamShade',
  'cloud0',
  'cloud1',
  'cloud2',
  'cloud3',
  'cloud4',
  'cloud5',
  'cloud6',
  'mistLow',
  'mistHigh',
  'auroraLow',
  'auroraHigh',
  'scorch',
  'mote',
];

export const LOOK_NUMBERS = [
  'hazeReach',
  'streaks',
  'sunSize',
  'aurora',
  'clearness',
  'groundMist',
  'mistTop',
  'glitterWidth',
  'foamWidth',
  'cloudBase',
  'floatSolid',
];

export const toWord = (name) => name.replace(/([A-Z]|\d+)/g, '_$1').toUpperCase();

const defineAll = (names, array) =>
  names.map((name, i) => `#define ${toWord(name)} ${array}[${i}]`).join('\n');

export const LOOK_GLSL = `
  uniform vec3 uLook[${LOOK_COLORS.length}];
  uniform float uKnobs[${LOOK_NUMBERS.length}];
  ${defineAll(LOOK_COLORS, 'uLook')}
  ${defineAll(LOOK_NUMBERS, 'uKnobs')}
`;

const pick = (names, values) =>
  names.map((name) => {
    if (values[name] === undefined) {
      throw new Error(`A world's look has no "${name}"`);
    }

    return values[name];
  });

export const packLook = ({ colors, numbers }) => ({
  colors: new Float32Array(pick(LOOK_COLORS, colors).flat()),
  numbers: new Float32Array(pick(LOOK_NUMBERS, numbers)),
});
