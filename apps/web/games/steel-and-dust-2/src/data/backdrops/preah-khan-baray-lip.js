const LENGTHS = ['west', 'weir', 'isle', 'pool', 'cart', 'road', 'stair'];

// the bank the bull walks on: seven lengths of one picture, so none may be moved sideways
export const BARAY_LIP = Object.fromEntries(
  LENGTHS.map((name) => [`bed-lip-${name}`, { file: `baray/painted-lip-${name}`, anchor: 'left' }]),
);
