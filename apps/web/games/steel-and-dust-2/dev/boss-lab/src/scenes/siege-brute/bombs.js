const bombs = { move: 'siegeBombs', ticks: 150 };
const more = { ...bombs, move: 'siegeMoreBombs', angry: true, ticks: 170 };

export const BOMB_SCENES = {
  name: 'Fire bombs',
  scenes: [
    { ...bombs, id: 'bombs-hit', name: 'Hits a hero who stands still', hero: 200, from: 310 },
    {
      ...{ ...bombs, id: 'bombs-between', name: 'Hero stands between two marks' },
      ...{ hero: 200, from: 310, keys: [['right', 24, 40]] },
    },
    { ...bombs, id: 'bombs-left', name: 'Left end: bombs fall on the stairs', hero: 40, from: 240 },
    { ...bombs, id: 'bombs-right', name: 'Right end', hero: 356, from: 240 },
    { ...bombs, id: 'bombs-close', name: 'Hero stands at his feet', hero: 276, from: 290 },
    { ...more, id: 'bombs-five', name: 'Angry: five bombs', hero: 200, from: 310 },
    {
      ...more,
      id: 'bombs-five-left',
      name: 'Angry: five bombs at the left end',
      hero: 40,
      from: 260,
    },
    {
      ...{ ...bombs, id: 'bombs-air', name: 'Hero is in the air over the fire' },
      ...{ hero: 200, from: 310, keys: [['jump', 60, 76]] },
    },
  ],
};
