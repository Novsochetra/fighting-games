import { isTyping } from '../../tour/src/editor/editor-keys.js';
import { ACTS } from './acts.js';
import { goTo } from './show-frame.js';

const FAR = 10;
const WAYS = { ArrowLeft: -1, ArrowRight: 1 };
const KEYS = {
  ...{ ' ': 'play', ArrowUp: 'up', ArrowDown: 'down' },
  ...{ s: 'speed', z: 'zoom', b: 'boxes', a: 'sheet', g: 'good', n: 'note' },
};

const nameOf = ({ key }) => KEYS[key.length > 1 ? key : key.toLowerCase()];

function useKey(lab, event) {
  const way = WAYS[event.key];
  if (way) {
    goTo(lab, lab.at + way * (event.shiftKey ? FAR : 1));
    return true;
  }

  const name = nameOf(event);
  ACTS[name]?.(lab);

  return Boolean(name);
}

export function wireKeys(lab) {
  lab.doc.addEventListener('keydown', (event) => {
    if (event.key === 'Escape' && lab.isNoting) {
      ACTS.note(lab);
    } else if (!isTyping(event) && !event.metaKey && !event.ctrlKey && useKey(lab, event)) {
      event.preventDefault();
    }
  });
}
