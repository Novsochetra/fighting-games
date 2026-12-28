const FAR = [58, 76];
// Red Whirl and Storm Rise come after heavies that carry him on, so the one behind stands close; the
// last heavy throws the one ahead out of reach, and Storm Rise has only the one behind to lift
const BOTH_SIDES = [-20, 22];
const NEAR_AND_FAR = [22, 70];
const IN_A_LINE = [30, 54, 78];

const HOOK_PULL = { raiders: [16, 66] };

export const REDSTORM_DEMOS = {
  combos: [
    {
      id: 'sky',
      name: 'Long Pull to the sky',
      steps: ['DL', 'L1', 'L2', 'L3', 'L4', 'L5', 'follow', 'AL', 'AL2', 'AL3', 'AK', 'AS'],
      raiders: FAR,
      tip: 'The hook drags them to you from far away. Hit them up, keep ↑ held and go after them.',
    },
    {
      id: 'whirl',
      name: 'Pull into the whirl',
      steps: ['DL', 'K1', 'K2', 'S2'],
      raiders: [-24, 74],
      tip: 'One stands behind you, one far ahead. Pull the far one in, then hit them both.',
    },
    {
      id: 'line',
      name: 'Chain Throw',
      steps: ['C1'],
      raiders: IN_A_LINE,
      tip: 'Hold it for a short time, then let go. The hook flies far and hits all of them in a line.',
    },
    {
      id: 'cyclone',
      name: 'Red Cyclone',
      steps: ['C2'],
      raiders: BOTH_SIDES,
      tip: 'Hold it to the end, then let go. The chain spins and hits in front and behind.',
    },
  ],
  techniques: {
    S1: {
      raiders: NEAR_AND_FAR,
      tip: 'The hook drags in the far one too. Then one kick sends them all away.',
    },
    S2: { raiders: BOTH_SIDES, tip: 'The chain spins round him. It hits in front and behind.' },
    S3: {
      raiders: BOTH_SIDES,
      tip: 'He spins up into the air. The raider behind him goes up too.',
    },
    AS: { tip: 'He dives down and forward with the hook. The raider falls down.' },
  },
  tuned: {
    light: HOOK_PULL,
    charge: { raiders: BOTH_SIDES },
    sweep: {
      name: 'Long Pull',
      raiders: FAR,
      tip: 'The hook drags raiders to your feet from far away. Then hit them.',
    },
    L4: HOOK_PULL,
    L5: HOOK_PULL,
    K2: { raiders: BOTH_SIDES },
    C1: { raiders: IN_A_LINE },
    C2: { raiders: BOTH_SIDES },
    DL: { raiders: FAR },
    S1: { raiders: NEAR_AND_FAR },
    S2: { raiders: BOTH_SIDES },
    S3: { raiders: BOTH_SIDES },
  },
  ultimate: 'Use it when raiders stand far apart. The hook drags them all to him first.',
};
