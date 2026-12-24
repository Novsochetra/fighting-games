import { capElements, hintsFor } from './key-caps.js';

export function createKeyStrip(list) {
  let shown = null;

  const row = (hint) => {
    const item = list.ownerDocument.createElement('li');
    item.append(hint.text, ...capElements(list.ownerDocument, hint));

    return item;
  };

  return {
    show(situation) {
      if (situation === shown) {
        return;
      }

      shown = situation;
      list.replaceChildren(...hintsFor(situation).map(row));
    },
  };
}
