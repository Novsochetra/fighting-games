import { ON_POT } from './on-pot.js';

const gun = { move: 'siegeGun', ticks: 180 };

export const GUN_SCENES = {
  name: 'Belly gun',
  scenes: [
    { ...gun, id: 'gun-hits', name: 'Hits a hero who stands still', hero: 160, from: 290 },
    {
      ...{ ...gun, id: 'gun-jump', name: 'Hero jumps both bursts', hero: 170, from: 290 },
      keys: [
        ['jump', 50, 72],
        ['jump', 100, 122],
      ],
    },
    { ...gun, id: 'gun-close', name: 'Hero stands inside the gun', hero: 262, from: 290 },
    {
      ...{ ...gun, id: 'gun-behind', name: 'Hero runs behind him before the shots' },
      ...{ hero: 262, from: 280, keys: [['right', 32, 70]] },
    },
    { ...gun, id: 'gun-pit', name: 'Hero in the low floor on the left', hero: 104, from: 260 },
    { ...gun, id: 'gun-stairs', name: 'Hero high on the stairs', hero: 40, from: 240 },
    { ...gun, ...ON_POT, id: 'gun-pot', name: 'Hero stands on the pot', from: 290 },
    { ...gun, id: 'gun-right', name: 'He shoots to the right, up the step', hero: 340, from: 180 },
    { ...gun, id: 'gun-far', name: 'Longest shot', hero: 130, from: 320 },
    {
      ...{
        ...gun,
        id: 'gun-angry',
        name: 'Angry: three bursts',
        move: 'siegeLongGun',
        angry: true,
      },
      ...{ ticks: 220, hero: 170, from: 290 },
      keys: [
        ['jump', 42, 56],
        ['jump', 81, 95],
        ['jump', 120, 134],
      ],
    },
    {
      ...{ ...gun, id: 'gun-two', name: 'Two heroes in one line', partner: 'ember' },
      ...{ hero: 190, second: 150, from: 290 },
    },
  ],
};
