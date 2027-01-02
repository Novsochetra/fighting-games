import { VIEW_WIDTH } from '../../../../src/config.js';
import { showFrame } from '../show-frame.js';
import { partShown } from './draw-screen.js';

// close up, a drag moves what is shown; the boss is followed again once the zoom changes
export function wireScreen(lab) {
  const { screen } = lab.parts;
  screen.addEventListener('pointermove', (event) => {
    if (!event.buttons || lab.zoom === 1 || !lab.frames.length) {
      return;
    }

    const part = partShown({ zoom: lab.zoom, center: lab.center ?? lab.frames[lab.at].focus });
    const box = screen.getBoundingClientRect();
    const size = Math.min(box.width / screen.width, box.height / screen.height) * screen.width;
    const unit = VIEW_WIDTH / lab.zoom / size;
    lab.center = {
      x: part.x + part.width / 2 - event.movementX * unit,
      y: part.y + part.height / 2 - event.movementY * unit,
    };
    showFrame(lab);
  });
}
