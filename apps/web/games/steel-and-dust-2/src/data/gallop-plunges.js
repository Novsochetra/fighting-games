// the water a body throws up as it goes into the lake, in the paint of the horse's own spray: what is
// thrown, how many ticks after he goes in, where, turned which way, and how long each frame stays. All of
// it stands behind the raft; `low` is how far under the deck's edge its foam lies over what is there, and
// `clear` how far off the hull that still is
export const PLUNGE = {
  ticks: 74,
  low: 7,
  clear: 26,
  parts: [
    { name: 'npSprayFan', from: 5, along: -8, facing: 1, every: 5, frames: 6 },
    { name: 'npSprayFan', from: 5, along: 8, facing: -1, every: 5, frames: 6 },
    { name: 'npGreatSpray', from: 0, along: 0, facing: 1, every: 5, frames: 8 },
  ],
  rings: [
    { name: 'npHoofRings', from: 26, along: -15, facing: 1, every: 11, frames: 4 },
    { name: 'npHoofRings', from: 30, along: 17, facing: -1, every: 11, frames: 4 },
  ],
};
