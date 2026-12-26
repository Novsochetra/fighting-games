// how near two words stand to be read as one, how long an old one is still in the way, and how far
// over it the next goes
const NEAR = { x: 64, y: 9 };
const LASTS = 56;
const OVER = 10;

const isWord = ({ big, text }) => big || text === 'block';

const inTheWay = (word, other) =>
  other.placed &&
  other.time < LASTS &&
  Math.abs(other.x - word.x) < NEAR.x &&
  Math.abs(other.y - word.y) < NEAR.y;

// one of a kind at a time, each new one over the last, so three raiders thrown over the side at once
// are still read
export function placeWords(game) {
  const fresh = game.floaters.filter((floater) => isWord(floater) && !floater.placed);
  for (const word of fresh) {
    game.floaters = game.floaters.filter(
      (other) => other === word || !other.placed || other.text !== word.text,
    );
    word.placed = true;
    const others = game.floaters.filter((other) => other !== word);
    for (let i = 0; i < 6 && others.some((other) => inTheWay(word, other)); i++) {
      word.y -= OVER;
    }
  }
}
