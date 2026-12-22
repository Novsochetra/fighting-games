export const SHIELD_SECONDS = 3;
export const RETURN_SECONDS = 3.2;
export const RAIL_COUNT = 4;
export const MEND_AFTER = 6;
export const MEND_RATE = 9;

export const GUN = {
  reach: 950,
  cone: 0.085,
  gap: 0.075,
  damage: 2.4,
  speed: 1500,
};

export const LOCK = {
  reach: 2700,
  cone: 0.42,
  seconds: 0.65,
};

export const MISSILE = {
  damage: 56,
  topSpeed: 690,
  push: 620,
  life: 7,
  turn: 2.1,
  blast: 17,
  dodge: 420,
};

export const DOGFIGHT = { seconds: 240, goal: 10 };

export const BOT_NAMES = ['Sovann', 'Bopha', 'Vichea', 'Kosal', 'Chanthy', 'Dara', 'Rithy'];

export const BOT_LEVELS = [
  { name: 'Easy', effort: 0.62, wobble: 0.055, patience: 7, dodge: 0.25, gun: 0.2, crowd: 1 },
  { name: 'Normal', effort: 0.82, wobble: 0.028, patience: 4.4, dodge: 0.5, gun: 0.4, crowd: 1 },
  { name: 'Hard', effort: 1, wobble: 0.01, patience: 2.2, dodge: 0.85, gun: 0.72, crowd: 2 },
];
