const MOVE = ['KeyW', 'KeyA', 'KeyS', 'KeyD'];
const ARROWS = ['ArrowLeft', 'ArrowUp', 'ArrowDown', 'ArrowRight'];

const LOOK = { codes: ARROWS, text: 'Look round' };
const SPIN = { codes: ['KeyQ', 'KeyR'], text: 'Turn the view' };
const PHOTO = { codes: ['KeyC'], text: 'Take a photo' };
const LAMP = { codes: ['KeyL'], text: 'Light' };
const VIEW = { codes: ['KeyV'], text: 'Change view' };
const LEAVE = { codes: ['KeyT'], text: 'Take off' };
const FAR = { codes: ['KeyM'], text: 'See the stars from far' };
const SHOW_SHIP = { codes: ['KeyG'], text: 'Hide or show the ship' };
const NEAR = { codes: ['Enter'], text: 'Fly there' };

// the most useful keys come first, as the edge of the screen has room for six of them
export const KEY_GUIDE = [
  {
    id: 'walk',
    title: 'On foot',
    keys: [
      { codes: MOVE, text: 'Walk' },
      { codes: ['ShiftLeft'], text: 'Run' },
      { codes: ['Space'], text: 'Jump' },
      { codes: ['KeyF'], text: 'Fly' },
      SPIN,
      { codes: ['KeyE'], text: 'Study animal' },
      LAMP,
      LEAVE,
      VIEW,
      LOOK,
    ],
  },
  {
    id: 'fly',
    title: 'Jetpack',
    keys: [
      { codes: MOVE, text: 'Fly' },
      { codes: ['KeyE'], text: 'Up' },
      { codes: ['KeyX'], text: 'Down, then land' },
      SPIN,
      { codes: ['ShiftLeft'], text: 'Faster' },
      LOOK,
      { codes: ['KeyF'], text: 'Drop' },
      LAMP,
    ],
  },
  {
    id: 'swim',
    title: 'In the water',
    keys: [
      { codes: MOVE, text: 'Swim' },
      { codes: ['KeyE'], text: 'Up' },
      { codes: ['KeyX'], text: 'Dive' },
      SPIN,
      { codes: ['ShiftLeft'], text: 'Faster' },
      LOOK,
      LAMP,
      { codes: ['KeyF'], text: 'Fly out' },
    ],
  },
  {
    id: 'ship',
    title: 'In the ship',
    keys: [
      { codes: ['KeyW', 'KeyS'], text: 'Go, slow down' },
      { codes: ['KeyA', 'KeyD'], text: 'Turn the ship' },
      SPIN,
      { codes: ['ShiftLeft'], text: 'Boost' },
      { codes: ['Enter'], text: 'Fly there, or land' },
      SHOW_SHIP,
      FAR,
      { codes: ['Digit1', 'Digit8'], text: 'Fly to one in the list', isRange: true },
      { codes: ['KeyE', 'KeyX'], text: 'Nose up, nose down' },
      LOOK,
      { codes: ['Minus', 'Equal'], text: 'Zoom, as far as the whole universe' },
    ],
  },
  {
    id: 'orbit',
    title: 'Planets',
    keys: [
      { codes: ['Digit1', 'Digit9'], text: 'Go to planet', isRange: true },
      { codes: ['KeyT'], text: 'Land' },
      { codes: ['KeyG'], text: 'Fly the ship' },
      FAR,
      { codes: ['Space'], text: 'Play time' },
      LOOK,
      SPIN,
    ],
  },
  {
    id: 'star',
    title: 'Lone star',
    keys: [
      { codes: ['KeyG'], text: 'Fly the ship' },
      FAR,
      { codes: ['Space'], text: 'Play time' },
      LOOK,
      SPIN,
    ],
  },
  {
    id: 'map',
    title: 'Among the stars',
    keys: [
      { codes: MOVE, text: 'Fly the ship' },
      NEAR,
      { codes: ['Minus', 'Equal'], text: 'Zoom' },
      SHOW_SHIP,
      SPIN,
      { codes: ['KeyM'], text: 'Go closer' },
      LOOK,
      { codes: ['ShiftLeft'], text: 'Boost' },
      { codes: ['KeyE', 'KeyX'], text: 'Nose up, nose down' },
      { codes: ['Space'], text: 'Play time' },
    ],
  },
  {
    id: 'time',
    title: 'Time',
    keys: [
      { codes: ['KeyP'], text: 'Play or pause' },
      { codes: ['BracketLeft', 'BracketRight'], text: 'Slower, faster' },
      { codes: ['Comma', 'Period'], text: 'Last, next big moment' },
    ],
  },
  {
    id: 'photo',
    title: 'Photo mode',
    keys: [
      { codes: ['Space'], text: 'Take the photo' },
      LOOK,
      SPIN,
      { codes: ['Minus', 'Equal'], text: 'Lens' },
      { codes: ['KeyC'], text: 'Close' },
    ],
  },
  {
    id: 'screen',
    title: 'Screen',
    keys: [
      PHOTO,
      { codes: ['KeyO'], text: 'Customize' },
      { codes: ['Digit1', 'Digit7'], text: 'Pick a tab in it', isRange: true },
      { codes: ['KeyN'], text: 'Sound' },
      { codes: ['KeyK'], text: 'All keys' },
      { codes: ['KeyH'], text: 'Hide the screen' },
      { codes: ['Escape'], text: 'Close' },
    ],
  },
];
