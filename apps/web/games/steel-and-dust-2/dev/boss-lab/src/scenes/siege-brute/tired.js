const STRIKES = [20, 40, 60, 80, 100].map((at) => ['light', at]);
const hot = { move: 'siegeOverheated', hero: 250, from: 290 };

export const TIRED_SCENES = {
  name: 'Tired and angry',
  scenes: [
    { ...hot, id: 'hot', name: 'Too hot: kneels and gets up', ticks: 160 },
    { ...hot, id: 'hot-struck', name: 'Hero strikes the open belly', ticks: 160, keys: STRIKES },
    {
      ...{ ...hot, id: 'shut-struck', name: 'Hero strikes the shut belly (small damage)' },
      ...{ move: 'siegeGun', ticks: 120, keys: STRIKES },
    },
    { ...hot, id: 'spent', name: 'Out of breath after a charge', move: 'siegeSpent', ticks: 120 },
    { ...hot, id: 'roar', name: 'Steam roar at half health', move: 'siegeWrath', ticks: 110 },
    {
      ...{ id: 'roar-wall', name: 'Steam roar with his back at the wall', move: 'siegeWrath' },
      ...{ ticks: 110, hero: 240, from: 320 },
    },
    {
      ...{ id: 'full-siege', name: 'Full Siege: his last big move', move: 'siegeFullSiege' },
      ...{ ticks: 620, hero: 200, from: 300, angry: true },
    },
    {
      ...{ id: 'walk', name: 'Walks to the hero', move: 'siegeStand', ticks: 42 },
      ...{ hero: 150, from: 320 },
    },
  ],
};
