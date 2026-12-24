import { KEY_GUIDE } from '../data/keys.js';
import { capElements } from './key-caps.js';

const make = (document, tag, ...children) => {
  const element = document.createElement(tag);
  element.append(...children);

  return element;
};

function section(document, { title, keys }) {
  const rows = keys.map((entry) =>
    make(
      document,
      'div',
      make(document, 'dt', ...capElements(document, entry)),
      make(document, 'dd', entry.text),
    ),
  );

  return make(document, 'section', make(document, 'h3', title), make(document, 'dl', ...rows));
}

export function createKeyGuide(dialog) {
  const { ownerDocument: document } = dialog;

  const sections = KEY_GUIDE.map((group) => section(document, group));

  dialog.querySelector('#guideSheet').replaceChildren(make(document, 'div', ...sections));
  dialog.querySelector('#guideClose').addEventListener('click', () => dialog.close());
  dialog.addEventListener('click', ({ target }) => {
    if (target === dialog) {
      dialog.close();
    }
  });

  return {
    get isOpen() {
      return dialog.open;
    },

    toggle() {
      if (dialog.open) {
        dialog.close();
      } else {
        dialog.showModal();
      }
    },
  };
}
