import { loudWords } from '../hud/loud-words.js';
import { platesShown } from '../hud/plates-shown.js';
import { HUD_BOTTOM } from '../hud/top-bar.js';
import { meets } from '../hud/word-spots.js';
import { ARROW, LIFT } from './exit-arrow.js';

const UNDER_PANELS = HUD_BOTTOM + 3;

// how far it has slid aside, kept while its floor waits
const slides = new WeakMap();

// all the arrow passes over as it bobs, on the screen
const boxAt = ({ x, width, top }, aside) => ({
  left: Math.round(x + width / 2 - ARROW.width / 2) - aside,
  top,
  width: ARROW.width,
  height: ARROW.height + 2 * ARROW.bob,
});

// how far left it goes, over its own floor still, to be read beside what the HUD has written there
export function asideOf(spot, plates) {
  const most = Math.max(0, Math.floor((spot.width - ARROW.width) / 2));
  const steps = Array.from({ length: most + 1 }, (_, aside) => aside);

  return steps.find((aside) => !plates.some((plate) => meets(boxAt(spot, aside), plate))) ?? most;
}

// a pixel a tick, so that it never jumps as a combo comes or goes
function slideTo(stage, goal, tick) {
  const last = slides.get(stage) ?? { aside: goal, tick };
  const way = Math.sign(goal - last.aside);
  const aside =
    last.aside + way * Math.min(Math.abs(goal - last.aside), Math.abs(tick - last.tick));
  slides.set(stage, { aside, tick });

  return aside;
}

// a floor high over the road has its arrow up behind the panels of the HUD: where a mission's words keep clear of
// each other (`outlinedWords`), it hangs under them and beside the combo
export function clearArrow(game, { x, width, floor }) {
  if (!loudWords(game).outlined) {
    return {};
  }

  const own = floor - LIFT - ARROW.height - ARROW.bob;
  const top = Math.max(own, UNDER_PANELS);
  const spot = { x: x - game.camera.x, width, top };
  const aside = slideTo(game.stage.exit, asideOf(spot, platesShown(game)), game.tickCount);

  return { lift: LIFT + own - top, aside };
}
