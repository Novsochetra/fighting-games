// a frame of many pieces is written as one line of numbers (tools/pack_enemy_sheets.py)
export const numbersOf = (strips) =>
  strips.map((frames) => frames.map((frame) => frame.split(' ').map(Number)));
