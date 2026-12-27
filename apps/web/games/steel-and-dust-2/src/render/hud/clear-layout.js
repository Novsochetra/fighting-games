import { VIEW_WIDTH } from '../../config.js';

const MIDDLE = {
  card: { x: VIEW_WIDTH / 2, y: 84, scale: 5 },
  // under the clear card, clear of its second line
  summary: { x: (VIEW_WIDTH - 208) / 2, y: 121, width: 208, height: 58, cell: 64 },
};

// one who yields stands in his wall as stone, and the picture he leaves is the road's last: nothing is written
// over it. The words lie on the paving under everybody's feet, and the loot in a row under the purse, in what
// sky there is over the sun
const ROUND_HIM = {
  card: { x: VIEW_WIDTH / 2, y: 200, scale: 4, outline: 2, oneLine: true },
  summary: { right: VIEW_WIDTH - 1, y: 46, height: 19, inRow: true },
};

// told there it lies where a phone has its buttons, which stand aside for it (main.js)
export const isToldRoundHim = (game) =>
  Boolean(game?.clearTime && game.boss?.yielding && game.boss.def?.yields?.low);

export const clearLayout = (game) => (isToldRoundHim(game) ? ROUND_HIM : MIDDLE);
