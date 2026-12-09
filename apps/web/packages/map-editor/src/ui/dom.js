export function element(document, tag, { className, text, attrs = {} } = {}, children = []) {
  const node = document.createElement(tag);
  if (className) {
    node.className = className;
  }

  if (text !== undefined) {
    node.textContent = text;
  }

  Object.entries(attrs).forEach(([name, value]) => node.setAttribute(name, value));
  node.append(...children);

  return node;
}

// replaceChildren came only in Chrome 86, which the packages keep below
export function replaceContent(node, ...children) {
  node.textContent = '';
  node.append(...children);
}

export function button(document, text, onClick, attrs = {}) {
  const node = element(document, 'button', { text, attrs: { type: 'button', ...attrs } });
  node.addEventListener('click', onClick);

  return node;
}
