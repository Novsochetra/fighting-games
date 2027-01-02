const PARTS = ['boss', 'count', 'scenes', 'title', 'status', 'screen', 'sheet', 'slide', 'marks'];
const MORE_PARTS = ['buttons', 'frame', 'form', 'words', 'tell', 'key'];
const BUTTONS = ['back', 'play', 'ahead', 'speed', 'zoom', 'boxes', 'sheet', 'good', 'note'];

const named = (root, kind, names) =>
  Object.fromEntries(names.map((name) => [name, root.querySelector(`[data-${kind}="${name}"]`)]));

export function findParts(doc) {
  return {
    ...named(doc, 'lab', [...PARTS, ...MORE_PARTS]),
    on: named(doc, 'do', BUTTONS),
  };
}

export function readColors(doc) {
  const style = doc.defaultView.getComputedStyle(doc.documentElement);
  const color = (name) => style.getPropertyValue(name).trim();

  return {
    backdrop: color('--color-dusk'),
    line: color('--color-line'),
    boxes: {
      hero: color('--lab-hero'),
      boss: color('--lab-boss'),
      open: color('--lab-open'),
      waits: color('--lab-waits'),
      blow: color('--lab-blow'),
      swing: color('--lab-swing'),
    },
  };
}
