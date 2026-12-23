// The Ap drifts about her prey like a lantern on slow water and takes her turns in an order that can
// be learnt, never by chance: she glides to where a move starts, shows it, and is open for a moment
// after. She swoops from the side she is on, so a hero who stands with a thorn thicket between them has
// her on it; once torn she looks for an open side for a few moves. She keeps her hair for a hero on the
// ground and her swoop for one she can come at. At half health mist lies on the court, her swoops come
// in twos, her hair sweeps twice and she goes out more often. Below 40% five pale lights circle the
// hero and one of them is her
export const AP_KIT = {
  movement: 'lantern',
  greeting: 'apArrives',
  close: { range: 0, moves: ['hairLash'] },
  skills: [
    { move: 'apSwoop' },
    { move: 'hairLash' },
    { move: 'apWisps' },
    { move: 'lightsOut' },
    { move: 'stoneFall' },
  ],
  turns: ['hairLash', 'apWisps', 'apSwoop', 'lightsOut', 'hairLash', 'apSwoop', 'stoneFall'],
  rest: 44,
  ultimate: { move: 'falseLights', below: 0.4, every: 1500 },
  phaseTwo: {
    below: 0.5,
    pace: 1.25,
    cooldown: 0.6,
    turns: [
      'apSwoop',
      'lightsOut',
      'hairLash',
      'apWisps',
      'apSwoop',
      'stoneFall',
      'lightsOut',
      'hairLash',
    ],
    swaps: { hairLash: 'hairLashTwice' },
    chains: { apSwoop: 2 },
  },
};
