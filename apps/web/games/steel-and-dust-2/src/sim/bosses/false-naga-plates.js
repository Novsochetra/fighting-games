import { FX_COLORS } from '../../art/fx-colors.js';
import { addSparks } from '../fx/particles.js';

const SPARKS = { held: 7, shed: 3 };

function strikeSparks(game, { x, y }, count) {
  addSparks(game, { x, y, count, color: FX_COLORS.falseNagaSpark, speed: 2.6 });
}

// a blow it may not be hurt by yet glances off its plates: hard sparks, a dull clang and no number
export function turnAside(game, { x, y }) {
  strikeSparks(game, { x, y }, SPARKS.held);
  game.io.sfx('falseNagaPlate', false, { x });
}

// till it rests its plates are shut, and half of a blow is lost on them
export function shedBlow(game, { x, y }) {
  strikeSparks(game, { x, y }, SPARKS.shed);
  game.io.sfx('falseNagaPlate', false, { x, vol: 0.45 });
}
