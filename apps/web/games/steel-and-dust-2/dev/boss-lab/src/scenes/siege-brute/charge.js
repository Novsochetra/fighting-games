import { ON_POT } from './on-pot.js';

const charge = { move: 'siegeCharge', ticks: 220 };

export const CHARGE_SCENES = {
  name: 'Charge',
  scenes: [
    { ...charge, id: 'charge-hits', name: 'Runs a hero over', hero: 190, from: 320 },
    {
      ...{ ...charge, id: 'charge-jump', name: 'Hero jumps over him' },
      ...{
        hero: 200,
        from: 320,
        keys: [
          ['jump', 48, 70],
          ['right', 48, 88],
        ],
      },
    },
    { ...charge, id: 'charge-right', name: 'Runs to the right, up the step', hero: 280, from: 130 },
    {
      ...charge,
      id: 'charge-no-room',
      name: 'No room: his face is at the wall',
      hero: 60,
      from: 130,
    },
    {
      ...charge,
      id: 'charge-pit',
      name: 'Hero in the low floor on the left',
      hero: 104,
      from: 320,
    },
    { ...charge, id: 'charge-stairs', name: 'Hero high on the stairs', hero: 40, from: 300 },
    { ...charge, ...ON_POT, id: 'charge-pot', name: 'Hero stands on the pot', from: 320 },
    {
      ...charge,
      id: 'charge-inside',
      name: 'Hero stands inside him at the start',
      hero: 284,
      from: 290,
    },
    { ...charge, id: 'charge-angry', name: 'Angry: faster', angry: true, hero: 190, from: 320 },
    {
      ...{ ...charge, id: 'charge-two', name: 'Two heroes: both are hit', partner: 'ember' },
      ...{ hero: 220, second: 170, from: 320 },
    },
  ],
};
