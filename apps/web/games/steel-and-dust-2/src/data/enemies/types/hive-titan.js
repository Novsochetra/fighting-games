// the head floats behind the terrace and only the claws come over it (`apart`), so he is struck on whichever part
// a blow reaches (sim/bosses/hive-titan/)
export const HIVE_TITAN = {
  hiveTitan: {
    name: 'Hive Titan',
    sprite: 'hiveTitan',
    apart: true,
    wades: true,
    surfaces: { ticks: 1, quiet: true },
    halfWidth: 14,
    hurtShape: [16, 40, 32, 40],
    material: 'metal',
    hard: 0.5,
    hp: 355,
    speed: 0.5,
    range: 38,
    palette: 'brute',
    weapon: 'hammer',
    voicePitch: 0.4,
    scale: 1,
    armor: true,
    boss: true,
    callsHimself: true,
    namePlace: { x: 240, y: 60, scale: 2 },
    fightsAlone: true,
    yields: { banner: 'The sun is free', from: 'gives', isToldLater: true },
  },
};
