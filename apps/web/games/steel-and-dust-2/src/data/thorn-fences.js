// whoever is thrown or knocked back into thorns, once a throw: it throws them back off the canes
export const THORN_PRICK = {
  damage: 6,
  knockback: [1.6, -2],
  hitstop: 6,
  hitstun: 18,
};

export const THORNS = {
  // moving at the canes at least this fast, and this near them
  speed: 0.5,
  near: 3,
  // the canes stand this tall
  height: 44,
  canes: 7,
};
