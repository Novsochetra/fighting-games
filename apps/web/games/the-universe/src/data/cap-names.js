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
