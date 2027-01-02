const crush = { move: 'siegeCrush', ticks: 190 };

export const CRUSH_SCENES = {
  name: 'Big jump',
  scenes: [
    { ...crush, id: 'crush-hits', name: 'Lands on a hero who stands still', hero: 200, from: 300 },
    {
      ...{ ...crush, id: 'crush-run', name: 'Hero leaves the mark and jumps the wave' },
      ...{
        hero: 230,
        from: 300,
        keys: [
          ['left', 58, 84],
          ['jump', 96, 110],
        ],
      },
    },
    { ...crush, id: 'crush-under', name: 'Hero stands right under him', hero: 290, from: 290 },
    { ...crush, id: 'crush-stairs', name: 'Hero high on the stairs', hero: 40, from: 250 },
    { ...crush, id: 'crush-pit', name: 'Hero in the low floor on the left', hero: 104, from: 250 },
    { ...crush, id: 'crush-step', name: 'Lands on the small step', hero: 286, from: 200 },
    { ...crush, id: 'crush-wall', name: 'Hero at the right end', hero: 356, from: 200 },
    { ...crush, id: 'crush-angry', name: 'Angry: faster', angry: true, hero: 200, from: 300 },
    {
      ...{ ...crush, id: 'crush-two', name: 'Two heroes: he takes the far one', partner: 'ember' },
      ...{ hero: 260, second: 160, from: 300 },
    },
  ],
};
