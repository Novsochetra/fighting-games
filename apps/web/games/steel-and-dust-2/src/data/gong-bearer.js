// when and from where the Gong Bearer beats his gong, in ticks and world pixels
export const GONG = {
  // the shove is for a hero almost on him; past it he swings
  shoveReach: 20,
  shoveChance: 0.65,
  beatFrom: 60,
  beatTo: 200,
  // the wait before his first beating, and between one and the next
  firstWait: [70, 160],
  wait: [420, 600],
  // where the bronze hangs, ahead of his feet and over them
  ahead: 11,
  up: 16,
  // where no bats live, the third stroke only calls the raiders on, this long and this much faster
  hurryTicks: 180,
  hurry: 1.5,
  // how far the ring of each stroke runs out
  ringReach: [34, 52, 76],
};
