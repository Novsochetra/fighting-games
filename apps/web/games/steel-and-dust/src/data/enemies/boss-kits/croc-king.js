// The Crocodile King fights like the lake's own: he lies off at the length of a rush, gapes and
// rushes the raft with his jaws wide, and is left dazed at its edge if he misses; a hero who
// jumps over him is swatted out of the air by his tail. Below 40% he goes into a death roll, three
// times along the raft, each faster, then lies dazed. Below half health his rushes come two at a
// time
export const CROC_KING_KIT = {
  movement: 'lurker',
  close: { range: 56, moves: ['swipe', 'slam'] },
  skills: [
    { move: 'tailWhip', range: [0, 90], chance: 0.6, cooldown: 90, airborne: true },
    // from just past his bite's reach: a hero standing off a little is never left unthreatened
    { move: 'jawsRush', range: [57, 400], chance: 0.05, cooldown: 300 },
  ],
  ultimate: { move: 'deathRoll', below: 0.4, every: 1500 },
  phaseTwo: { below: 0.5, pace: 1.2, cooldown: 0.7, chains: { jawsRush: 2 } },
};
