// the fourteenth mission, Phnom Kulen at dawn: the trail's rope bridge that gives way over the
// gully, its jar, crate, basket and sacks, its stake fences and its bamboo and log decks
export const KULEN_SCENARIO = {
  mission: 13,
  seed: 1414,
  ticks: 4800,
  sampleEvery: 30,
  renderEvery: 240,
  // the bot walks into the trail's stake fence once the raiders round it are down and cannot see
  // it: it is broken by hand
  scheduled: {
    600: ['fill'],
    1200: ['w3'],
    1400: ['light'],
    1430: ['light'],
    1460: ['light'],
    1490: ['light'],
    1520: ['light'],
    2400: ['w2'],
    3000: ['fill'],
    3600: ['w4'],
  },
};
