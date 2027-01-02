function sceneButton(doc, scene, onPick) {
  const item = doc.createElement('button');
  Object.assign(item, { type: 'button', textContent: scene.name });
  item.dataset.scene = scene.id;
  item.addEventListener('click', () => onPick(scene));

  return item;
}

export function buildList(parts, groups, onPick) {
  const doc = parts.scenes.ownerDocument;
  const items = groups.flatMap(({ name, scenes }) => {
    const heading = Object.assign(doc.createElement('h3'), { textContent: name });

    return [heading, ...scenes.map((scene) => sceneButton(doc, scene, onPick))];
  });
  parts.scenes.replaceChildren(...items);
}

export function refreshList(parts, { states, current }) {
  const items = [...parts.scenes.querySelectorAll('button')];
  for (const item of items) {
    const isCurrent = item.dataset.scene === current.id;
    item.setAttribute('aria-current', String(isCurrent));
    item.dataset.state = states.of(item.dataset.scene);
    if (isCurrent) {
      item.scrollIntoView({ block: 'nearest' });
    }
  }

  const good = items.filter(({ dataset }) => dataset.state === 'good').length;
  parts.count.textContent = `${good} of ${items.length} are good`;
}
