const ALL_BUTTONS = 0x1ffff;

const isWhole = (value, max) => Number.isInteger(value) && value >= 0 && value <= max;

function readJson(text) {
  try {
    return JSON.parse(text);
  } catch {
    return null;
  }
}

// what a phone says on its direct link: the buttons it holds and its count, as on the relay
export function readPadMessage(text) {
  const message = readJson(text);
  const fits = isWhole(message?.held, ALL_BUTTONS) && isWhole(message?.seq, 2 ** 31);

  return fits ? { held: message.held, seq: message.seq } : null;
}
