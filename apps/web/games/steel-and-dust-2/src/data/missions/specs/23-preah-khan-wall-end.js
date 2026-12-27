// Past the roof that falls the road is the galleries' (their sheet begins there, 300 before their left wall), but the
// screen of the wall's last fight looks 68 px on. So this is laid from the galleries' own lists, by their offsets

// nobody walks here: the wall he stops at is `painted-end`, and what is open over it shows the evening
export const HALL_END_HOLLOWS = [[-304, -208, 216, -56]];

export const HALL_END = [
  // the rest of the hall of the wall's own list
  [-346, 'painted-hall', 'behind', -128],
  // counted from the top of the galleries' wall, 32 over the screen
  [-256, 'painted-end', 'behind', -264],
];
