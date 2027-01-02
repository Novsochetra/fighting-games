const hammer = { move: 'siegeHammer', ticks: 130 };

export const HAMMER_SCENES = {
  name: 'Hammer',
  scenes: [
    { ...hammer, id: 'hammer-hits', name: 'Hits a hero who stands still', hero: 210, from: 290 },
    {
      ...{ ...hammer, id: 'hammer-jump', name: 'Hero steps back and jumps the wave' },
      ...{
        hero: 190,
        from: 290,
        keys: [
          ['left', 8, 44],
          ['jump', 55, 67],
        ],
      },
    },
    {
      ...{ ...hammer, id: 'hammer-behind', name: 'Hero runs under him, behind his back' },
      ...{ hero: 240, from: 262, keys: [['right', 27, 66]] },
    },
    {
      ...hammer,
      id: 'hammer-far',
      name: 'Hero is far away: he comes closer',
      hero: 130,
      from: 320,
    },
    {
      ...hammer,
      id: 'hammer-pit',
      name: 'Hero in the low floor on the left',
      hero: 104,
      from: 240,
    },
    { ...hammer, id: 'hammer-stairs', name: 'Hero high on the stairs', hero: 40, from: 200 },
    { ...hammer, id: 'hammer-wall', name: 'Hero at the right end', hero: 356, from: 260 },
    { ...hammer, id: 'hammer-right', name: 'He strikes to the right', hero: 280, from: 190 },
    {
      ...{ ...hammer, id: 'hammer-air', name: 'Hero jumps into the fist' },
      ...{ hero: 210, from: 290, keys: [['jump', 40, 54]] },
    },
    {
      ...{ ...hammer, id: 'hammer-angry', name: 'Angry: faster', angry: true },
      ...{
        hero: 210,
        from: 290,
        keys: [
          ['left', 4, 40],
          ['jump', 48, 60],
        ],
      },
    },
    {
      ...{ ...hammer, id: 'hammer-two', name: 'Two heroes, one on each side', partner: 'ember' },
      ...{ hero: 200, second: 340, from: 280 },
    },
  ],
};
