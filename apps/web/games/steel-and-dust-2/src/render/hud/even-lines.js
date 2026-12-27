// words on two lines as even as they allow, or on one where there is but one
export function evenLines(text) {
  const words = text.split(' ');
  const splits = words.map((_, i) => [words.slice(0, i).join(' '), words.slice(i).join(' ')]);
  const longest = (lines) => Math.max(...lines.map((line) => line.length));
  const best = splits.reduce((one, other) => (longest(other) < longest(one) ? other : one));

  return best.filter(Boolean);
}
