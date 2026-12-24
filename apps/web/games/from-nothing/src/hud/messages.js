const STAYS = 5200;
const FLASH_STAYS = 1400;
const LEAVES = 280;
const MOST = 3;

function rowsOf(document, { text, small }) {
  const title = document.createElement('strong');
  title.textContent = text;
  if (!small) {
    return [title];
  }

  const more = document.createElement('small');
  more.textContent = small;

  return [title, more];
}

export function createMessages(box, { setTimeout, clearTimeout }) {
  const document = box.ownerDocument;
  let cards = [];

  function leave(card) {
    clearTimeout(card.timer);
    cards = cards.filter((other) => other !== card);
    card.element.classList.add('leaving');
    setTimeout(() => card.element.remove(), LEAVES);
  }

  function write(card, words, stays) {
    clearTimeout(card.timer);
    card.element.replaceChildren(...rowsOf(document, words));
    card.element.dataset.kind = words.kind ?? '';
    card.timer = setTimeout(() => leave(card), stays);
  }

  function show(words, { stays = STAYS, group, items = [] } = {}) {
    const card = { element: document.createElement('div'), group, items };
    card.element.className = 'message';
    write(card, words, stays);

    box.prepend(card.element);
    cards.unshift(card);
    cards.slice(MOST).forEach(leave);
  }

  return {
    show,

    flash(text) {
      cards.filter(({ group }) => group === 'flash').forEach(leave);
      show({ text }, { stays: FLASH_STAYS, group: 'flash' });
    },

    // many stars can be born in one second, so they share a card
    gather(group, item, wordsOf) {
      const card = cards.find((other) => other.group === group);
      if (!card) {
        show(wordsOf([item]), { group, items: [item] });
        return;
      }

      card.items.push(item);
      write(card, wordsOf(card.items), STAYS);
    },
  };
}
