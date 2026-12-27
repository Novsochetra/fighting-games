// Krut fights from the air. He hangs over the hero's reach and drifts, dipping to beat a wing at one
// who comes under him, which no blow stops; a light blow does nothing to him but hurt, a heavy one
// brings him down on a knee, and from it he takes wing away from the hero. His shadow runs the floor
// before he swoops along it (jump, or stand behind a stone); he rears back and his wings blow a gale
// with two dust devils in it; he throws three feathers that stand in the paving, and one struck back
// brings him down from anywhere, a high perch too; and he climbs out of sight and drops where his
// shadow gathers, then stays down a long moment, the time to strike. Below half health the dust takes
// both ends of the screen: he goes into it, his eyes light, and he comes out of it twice. Below 40% he
// shakes his feathers over the whole floor, rank after rank. He never does one thing twice running: after
// a wing blow, or once he is up off his knee, comes a skill, the swoop, the gale and the feathers each
// once before the dust; and he never strikes from inside it. Two heroes would wear him down before his
// storms had come, so he has more health against them, and is held at a share of it till each has come once.
// Those he calls in are under the stick of a phone at first: they strike once they are out from under it
export const KRUT_KIT = {
  movement: 'soar',
  greeting: 'krutArrive',
  close: { range: 46, moves: ['krutBuffet'] },
  opensWith: ['krutSwoop', 'krutRear', 'krutFeathers'],
  keepsClear: true,
  hpForTwo: 1.6,
  holds: [
    { at: 0.4, until: 'krutIntoStorm' },
    { at: 0.15, until: 'krutTempest' },
  ],
  helpers: { single: ['shield'], strikeFrom: 70, waits: 240 },
  skills: [
    { move: 'krutSwoop', range: [40, 400], chance: 0.035, cooldown: 420 },
    { move: 'krutRise', range: [0, 400], chance: 0.03, cooldown: 560 },
    { move: 'krutFeathers', range: [50, 400], chance: 0.04, cooldown: 380 },
    { move: 'krutLowPerch', range: [30, 400], chance: 0.035, cooldown: 700 },
    { move: 'krutRear', range: [30, 400], chance: 0.025, cooldown: 900 },
    { move: 'krutPerch', range: [0, 400], chance: 0.045, cooldown: 900 },
  ],
  ultimate: { move: 'krutTempest', below: 0.4, every: 1700 },
  phaseTwo: {
    below: 0.5,
    pace: 1.25,
    cooldown: 0.75,
    opener: 'krutIntoStorm',
    swaps: { krutSwoop: 'krutIntoStorm' },
  },
};
