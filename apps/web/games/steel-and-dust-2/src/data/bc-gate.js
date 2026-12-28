// times are in ticks from the tick the sun is given back
export const BC_GATE = {
  door: 'banteayChhmarDoor',
  // one strip of pictures the door's size: its doorway from shut to open, then the flame of its bowl
  file: 'doors/banteay-chhmar-gate.png',
  frames: 6,
  flames: 3,
  flameTicks: 7,
  opensAfter: 214,
  frameTicks: 14,
  cues: [
    { after: 0, key: 'hiveTitanStone' },
    { after: 40, key: 'boom', vol: 0.3, rate: 1.3 },
    { after: 58, key: 'boom', vol: 0.22, rate: 1.3 },
    { after: 76, key: 'boom', vol: 0.34, rate: 1.1 },
  ],
};
