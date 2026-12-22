// The Yeak keeps his club's length from the hero and wades back from one who crowds him. Up close he
// sweeps the causeway at chest height (stand behind a stone, jump it or get out of its reach), slams
// his club down, a ring of water running out from it both ways, or stamps, so spouts burst up through
// the paving. From further off the slam sends a silty wave along the stones, and he throws a block of
// the drowned court that stays a while as a step. At half health he strikes the flood and it rises
// to the ankles, with drift coming over the causeway, and his waves come in pairs. Below 45% the
// Churning of the Flood sends three waves both ways, and leaves him spent
export const YEAK_KIT = {
  movement: 'slither',
  greeting: 'guardianRoar',
  close: { range: 112, moves: ['clubSweep', 'clubSlam', 'floodStamp'] },
  skills: [
    { move: 'floodWave', range: [110, 400], chance: 0.045, cooldown: 240 },
    { move: 'floodStamp', range: [0, 400], chance: 0.025, cooldown: 340 },
    { move: 'blockThrow', range: [90, 400], chance: 0.03, cooldown: 460 },
  ],
  ultimate: { move: 'churning', below: 0.45, every: 900 },
  phaseTwo: {
    below: 0.5,
    pace: 1.25,
    cooldown: 0.7,
    opener: 'highWater',
    chains: { floodWave: 2 },
  },
};
