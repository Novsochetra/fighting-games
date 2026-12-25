function make(document, tag, { text = '', ...properties } = {}) {
  const element = Object.assign(document.createElement(tag), properties);
  element.textContent = text;

  return element;
}

function rowOf(document, { name, value, share }) {
  const row = make(document, 'div');
  row.append(make(document, 'dt', { text: name }), make(document, 'dd', { text: value }));

  if (share !== undefined) {
    const bar = make(document, 'i');
    bar.style.setProperty('--share', share);
    row.append(bar);
  }

  return row;
}

function buttonOf(document, { label }, isMain) {
  return make(document, 'button', { text: label, className: isMain ? 'hot' : '' });
}

const shapeOf = ({ key, info, actions }) =>
  JSON.stringify([
    key,
    info.facts.map(({ share }) => share !== undefined),
    actions.map(({ label }) => label),
  ]);

export function createInfoPanel(box, { onClose, onAct }) {
  const document = box.ownerDocument;
  const [close, title, kind, story, facts, buttons] = [
    make(document, 'button', { text: 'Close', className: 'close' }),
    make(document, 'h3'),
    make(document, 'p', { className: 'kind' }),
    make(document, 'p'),
    make(document, 'dl'),
    make(document, 'div', { className: 'go' }),
  ];
  let shape = '';
  let actions = [];

  close.addEventListener('click', onClose);
  buttons.addEventListener('click', ({ target }) => {
    const action = actions[[...buttons.children].indexOf(target)];
    if (action) {
      onAct(action);
    }
  });
  box.querySelector('div').append(title, kind, story, facts);
  box.append(close, buttons);

  return {
    hide: () => (box.hidden = true),

    show(shown) {
      const { info } = shown;
      ({ actions } = shown);
      box.hidden = false;

      title.textContent = info.title;
      kind.textContent = info.kind;
      story.textContent = info.story;
      facts.replaceChildren(...info.facts.map((fact) => rowOf(document, fact)));

      // a button made again while a finger is on it would lose the press
      if (shape !== shapeOf(shown)) {
        shape = shapeOf(shown);
        buttons.replaceChildren(...actions.map((action, i) => buttonOf(document, action, i === 0)));
      }
    },
  };
}
