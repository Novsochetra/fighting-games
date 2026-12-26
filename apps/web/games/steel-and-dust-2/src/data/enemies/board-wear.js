// how a wooden board (`woodBoard`) gives way under light blows: after `from` of them it shows the
// cracks of that `stage`, and the blow that makes `BREAKS` gets through and breaks it in two. The
// cracks are rows of the Prow Bearer's own sheet, as a sheet of their own would be mostly empty
export const WEAR = [
  { from: 2, stage: 'cracked' },
  { from: 4, stage: 'split' },
];
export const BREAKS = 6;

export const wearOf = (hits = 0) => WEAR.filter(({ from }) => hits >= from).pop()?.stage ?? null;
// the strip that holds what a stage adds to `strip`, frame for frame
export const crackStrip = (stage, strip) => `${stage}-${strip}`;
