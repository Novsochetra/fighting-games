import { VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { heroesOf } from '../../sim/coop/heroes.js';
import { missionOf } from '../../sim/stage/mission.js';

const HERO = { half: 12, tall: 40 };
// a stick that floats moves with the thumb, so where the controls are is looked up again, now and then
const LOOKS_EVERY = 10;

// the heroes as they stand on the page, over a stage of this box
export function heroBoxes(heroes, { camera, stage }) {
  const [across, down] = [stage.width / VIEW_WIDTH, stage.height / VIEW_HEIGHT];

  return heroes.map(({ x, y }) => ({
    left: stage.left + (x - camera.x - HERO.half) * across,
    right: stage.left + (x - camera.x + HERO.half) * across,
    top: stage.top + (y - HERO.tall) * down,
    bottom: stage.top + y * down,
  }));
}

export const isOver = (box, heroes) =>
  heroes.some(
    (hero) =>
      hero.left < box.right &&
      hero.right > box.left &&
      hero.top < box.bottom &&
      hero.bottom > box.top,
  );

// a control thins out while a hero stands under it, on a road that asks for it (`padGivesWay`): a storm that
// takes both ends of the screen drives the heroes there
export function createPadGivesWay({ elements, game }) {
  let frames = 0;

  return function givePadWay() {
    if (frames++ % LOOKS_EVERY) {
      return;
    }

    const gives = game.mode === 'play' && Boolean(missionOf(game).padGivesWay);
    const stage = gives && elements.canvas.getBoundingClientRect();
    const heroes = gives ? heroBoxes(heroesOf(game), { camera: game.camera, stage }) : [];
    for (const control of elements.touch.querySelectorAll('[data-control]')) {
      const over = heroes.length > 0 && isOver(control.getBoundingClientRect(), heroes);
      control.classList.toggle('over-hero', over);
    }
  };
}
