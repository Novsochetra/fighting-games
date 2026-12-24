const STAYS = 5200;
const FLASH_STAYS = 1400;
const STAYS_WITH_BUTTON = 9000;
const LEAVES = 280;
const MOST = 3;

function rowOf(document, tag, text) {
  const row = document.createElement(tag);
  row.textContent = text;

  return row;
}

function rowsOf(document, { text, small, action }) {
  return [
    rowOf(document, 'strong', text),
    small && rowOf(document, 'small', small),
    action && rowOf(document, 'button', action.label),
  ].filter(Boolean);
}

function cardOf(document) {
  const element = document.createElement('div');
  element.className = 'message';

  return element;
}

function fill(card, words) {
  const { element } = card;
  element.replaceChildren(...rowsOf(element.ownerDocument, words));
  element.dataset.kind = words.kind ?? '';
  card.action = words.action;
}

// on the card, as its button may be written anew between a press and its release
function runWhenPressed(card, leave) {
  card.element.addEventListener('click', () => {
    const { action } = card;
    if (action) {
      leave(card);
      action.run();
    }
  });
}

export function createMessages(box, { setTimeout, clearTimeout }) {
  let cards = [];

  function leave(card) {
    clearTimeout(card.timer);
    card.action = null;
    cards = cards.filter((other) => other !== card);
    card.element.classList.add('leaving');
    setTimeout(() => card.element.remove(), LEAVES);
  }

  function write(card, words, stays = words.action ? STAYS_WITH_BUTTON : STAYS) {
    clearTimeout(card.timer);
    fill(card, words);
    card.timer = setTimeout(() => leave(card), stays);
  }

  function show(words, { stays, group, items = [] } = {}) {
    const card = { element: cardOf(box.ownerDocument), group, items };
    write(card, words, stays);
    runWhenPressed(card, leave);

    box.prepend(card.element);
    cards.unshift(card);
    cards.slice(MOST).forEach(leave);
  }

  return {
    show,

    // a button that leads to a place the player has left would lead nowhere
    forget: () => cards.filter(({ action }) => action).forEach(leave),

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
      write(card, wordsOf(card.items));
    },
  };
}
