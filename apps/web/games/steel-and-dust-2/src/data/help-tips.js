// `foe` is the enemy's place in assets/ui/help/foes.png, and a move's button is written with its
// keyboard key, as in the move list
export const TIPS = {
  basics: [
    {
      title: 'Red means danger',
      text: 'Raiders flash red before they strike. Dash through it: nothing hits you in a dash.',
    },
    { title: 'Break crates', text: 'The rations inside heal you.' },
    {
      title: 'Fill the ULT bar',
      text: 'Light hits fill it. Each heavy hit spends a little. Half a bar is enough for an ultimate.',
    },
    {
      title: 'Launch and follow',
      text: '↓ + K throws them up. Jump after them and keep hitting.',
    },
    {
      title: 'Keep the combo',
      text: 'The thin bar under the counter is your time for the next hit.',
    },
    { title: 'Turn a dash', text: 'Hold the other way, or dash again to go back.' },
    {
      title: 'One weapon for life',
      text: 'Some heroes use only their own. A weapon they pick up burns away and fills the ULT bar.',
    },
    { title: 'Too hard?', text: 'Change the difficulty in Settings at any time.' },
  ],
  enemies: [
    { foe: 1, title: 'Knife Slinger', text: 'Jump or dash over the knife, or hit it back.' },
    { foe: 2, title: 'Crossbow Sentry', text: 'Same trick: hit the bolt back at him.' },
    { foe: 3, title: 'Fire-Pot Bomber', text: 'Step out of the flames.' },
    {
      foe: 4,
      title: 'Bulwark',
      text: 'Blocks light hits. Go heavy, sweep low or get behind him.',
    },
    {
      foe: 5,
      title: 'Brass Juggernaut',
      text: 'Shrugs off small hits. Launch him or go heavy.',
    },
    { foe: 6, title: 'Mirage Witch', text: 'Vanishes and runs away. Chase her.' },
    { foe: 7, title: 'Dune Assassin', text: 'Vanishes, then appears behind you.' },
    { foe: 8, title: 'Sand Scorpion', text: 'Low to the ground. Sweep it or bounce on it.' },
  ],
  bosses: [
    { foe: 9, title: 'One on every road', text: 'A boss waits at the end, tougher each time.' },
    { title: 'Get off the red', text: 'Red ground means a slam or a charge is coming.' },
    {
      title: 'Save your ULT',
      text: 'It does only half its damage to a boss. Use it on raiders, or to finish him.',
    },
    { title: 'They come back', text: 'Bosses you have beaten guard later roads.' },
  ],
};
