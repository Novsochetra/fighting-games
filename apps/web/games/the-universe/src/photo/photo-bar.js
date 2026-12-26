import { SHAPES, SIZES, frameIn } from './picture-plan.js';

const TOO_BIG_FOR_A_PHONE = '8k';
const SHAPE_NAMES = { screen: 'Screen', wide: 'Wide', square: 'Square', tall: 'Tall' };

function addChoices(box, names, choose) {
  const buttons = Object.entries(names).map(([id, name]) => {
    const button = box.ownerDocument.createElement('button');
    button.textContent = name;
    button.addEventListener('click', () => choose(id));

    return { id, button };
  });
  box.append(...buttons.map(({ button }) => button));

  return (chosen) =>
    buttons.forEach(({ id, button }) => {
      button.classList.toggle('on', id === chosen);
      button.setAttribute('aria-pressed', String(id === chosen));
    });
}

function placeFrame(frame, screen, shape) {
  const { w, h } = frameIn(screen, shape);

  frame.style.width = `${w}px`;
  frame.style.height = `${h}px`;
}

export function createPhotoBar({ find, isPhone, change }) {
  const sizes = Object.keys(SIZES).filter((id) => !isPhone || id !== TOO_BIG_FOR_A_PHONE);
  const sizeNames = Object.fromEntries(sizes.map((id) => [id, id.toUpperCase()]));
  const shapeNames = Object.fromEntries(Object.keys(SHAPES).map((id) => [id, SHAPE_NAMES[id]]));

  const showShape = addChoices(find('photoShapes'), shapeNames, (shape) => change({ shape }));
  const showSize = addChoices(find('photoSizes'), sizeNames, (size) => change({ size }));
  find('photoLens').addEventListener('input', ({ target }) => change({ lens: 2 ** target.value }));
  find('photoCaption').addEventListener('change', ({ target }) =>
    change({ hasCaption: target.checked }),
  );

  return {
    show({ shape, size, lens, shortest, hasCaption }, screen) {
      showShape(shape);
      showSize(size);
      find('photoLens').min = Math.log2(shortest);
      find('photoLens').value = Math.log2(lens);
      find('photoCaption').checked = hasCaption;
      placeFrame(find('photoFrame'), screen, shape);
    },

    showWork(isWorking, note = '') {
      find('photoShoot').disabled = isWorking;
      find('photoShoot').textContent = isWorking ? 'Working' : 'Take photo';
      find('photoNote').textContent = note;
    },
  };
}
