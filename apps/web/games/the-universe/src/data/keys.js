const MOVE = ['KeyW', 'KeyA', 'KeyS', 'KeyD'];
const ARROWS = ['ArrowLeft', 'ArrowUp', 'ArrowDown', 'ArrowRight'];

const LOOK = { codes: ARROWS, text: 'Look round' };
const PHOTO = { codes: ['KeyC'], text: 'Take a photo' };
const LAMP = { codes: ['KeyL'], text: 'Light' };
const VIEW = { codes: ['KeyV'], text: 'Change view' };
const LEAVE = { codes: ['KeyT'], text: 'Take off' };
const MAP = { codes: ['KeyM'], text: 'Star map' };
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
      LOOK,
      { codes: ['KeyE'], text: 'Study animal' },
      LAMP,
      LEAVE,
      VIEW,
    ],
  },
  {
    id: 'fly',
    title: 'Jetpack',
    keys: [
      { codes: MOVE, text: 'Fly' },
      { codes: ['KeyE'], text: 'Up' },
      { codes: ['KeyQ'], text: 'Down, then land' },
      LOOK,
      { codes: ['ShiftLeft'], text: 'Faster' },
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
      { codes: ['KeyQ'], text: 'Dive' },
      LOOK,
      { codes: ['ShiftLeft'], text: 'Faster' },
      LAMP,
      { codes: ['KeyF'], text: 'Fly out' },
    ],
  },
  {
    id: 'ship',
    title: 'In the ship',
    keys: [
      { codes: ['KeyW', 'KeyS'], text: 'Go, slow down' },
      { codes: ['KeyA', 'KeyD'], text: 'Turn' },
      { codes: ['ShiftLeft'], text: 'Boost' },
      { codes: ['Enter'], text: 'Fly there, or land' },
      { codes: ['KeyG'], text: 'Leave ship' },
      MAP,
      { codes: ['Digit1', 'Digit8'], text: 'Fly to one in the list', isRange: true },
      { codes: ARROWS, text: 'Point the nose' },
      { codes: ['Minus', 'Equal'], text: 'Zoom, far out to the star map' },
    ],
  },
  {
    id: 'orbit',
    title: 'Planets',
    keys: [
      { codes: ['Digit1', 'Digit9'], text: 'Go to planet', isRange: true },
      { codes: ['KeyT'], text: 'Land' },
      { codes: ['KeyG'], text: 'Fly the ship' },
      MAP,
      { codes: ['Space'], text: 'Play time' },
      LOOK,
    ],
  },
  {
    id: 'star',
    title: 'Lone star',
    keys: [
      { codes: ['KeyG'], text: 'Fly the ship' },
      MAP,
      { codes: ['Space'], text: 'Play time' },
      LOOK,
    ],
  },
  {
    id: 'map',
    title: 'Star map',
    keys: [
      NEAR,
      { codes: ['Minus', 'Equal'], text: 'Zoom' },
      { codes: ['KeyM'], text: 'Close map' },
      { codes: ['Space'], text: 'Play time' },
      LOOK,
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

const CAPS = {
  ShiftLeft: 'Shift',
  Escape: 'Esc',
  BracketLeft: '[',
  BracketRight: ']',
  Comma: '<',
  Period: '>',
  Minus: '-',
  Equal: '+',
  ArrowLeft: '←',
  ArrowUp: '↑',
  ArrowDown: '↓',
  ArrowRight: '→',
};

export const capOf = (code) => CAPS[code] ?? code.replace(/^(Key|Digit)/, '');
