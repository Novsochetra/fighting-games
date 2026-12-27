import { isRiding } from '../../sim/stage/exits.js';
import { missionOf } from '../../sim/stage/mission.js';
import { drawText } from '../text/draw-text.js';

export const drawLoudText = (painter, value, look) =>
  drawText(painter, value, { ...look, edged: 'deep' });

// `top`: the row of the combo's count, `results`: the rows of its results under that, `bar`: how far its bar of
// time hangs under the count, `goY`: the row of GO, clear of all of it, `nameRows`: the rows a zone's name may take
const PLAIN = { draw: drawText, top: 40, results: [4, 12, 26, 34], bar: 27, goY: 92 };
const OUTLINED = {
  ...{ draw: drawLoudText, outlined: true },
  ...{ top: 51, results: [3, 12, 27, 36], bar: 28, goY: 104, nameRows: [54, 66, 78, 112] },
};

// how a mission writes its combo, its GO and its banners: straight on the sky, or, where cream and orange skies
// would swallow them (`outlinedWords`), on a deep dark edge and clear of the purse's panel
export const loudWords = (game) => (missionOf(game).outlinedWords ? OUTLINED : PLAIN);

// the words over the fighters of such a road lie on the screen itself (play-words.js), but on a ride, which
// carries them with it
export const isWrittenOnScreen = (game) => Boolean(loudWords(game).outlined) && !isRiding(game);
