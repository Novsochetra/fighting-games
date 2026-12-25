const MOVE = ['KeyW', 'KeyA', 'KeyS', 'KeyD'];
const DOWN = ['KeyC', 'KeyQ'];

const LAMP = { codes: ['KeyL'], text: 'Light' };
const VIEW = { codes: ['KeyV'], text: 'Change view' };
const LEAVE = { codes: ['KeyT'], text: 'Take off' };
const MAP = { codes: ['KeyM'], text: 'Star map' };
const NEAR = { codes: ['Enter'], text: 'Main button' };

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
      { codes: ['Space'], text: 'Up' },
      { codes: DOWN, text: 'Down, then land' },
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
      { codes: DOWN, text: 'Dive' },
      { codes: ['Space'], text: 'Up' },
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
      { codes: ['Enter'], text: 'Land or fly there' },
      { codes: ['KeyG'], text: 'Overview' },
      MAP,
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
    ],
  },
  {
    id: 'star',
    title: 'Lone star',
    keys: [{ codes: ['KeyG'], text: 'Fly the ship' }, MAP, { codes: ['Space'], text: 'Play time' }],
  },
  {
    id: 'map',
    title: 'Star map',
    keys: [
      NEAR,
      { codes: ['Minus', 'Equal'], text: 'Zoom' },
      { codes: ['KeyM'], text: 'Close map' },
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
    id: 'screen',
    title: 'Screen',
    keys: [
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
};

export const capOf = (code) => CAPS[code] ?? code.replace(/^(Key|Digit)/, '');
