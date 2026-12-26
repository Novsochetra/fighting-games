import { PLUNGE } from '../../data/gallop-plunges.js';

// a splash on this lake is thrown up in the paint of the horse's own spray (render/scene/gallop/
// plunges.js) in place of the one every lake has, and falls astern as all the water does
export function updatePlunges(game, gallop, passed) {
  for (const plunge of gallop.plunges) {
    plunge.time += 1;
    plunge.x -= passed;
  }

  const { lake } = gallop;
  const isHere = ({ kind, x }) => kind === 'splash' && x >= lake.from && x < lake.to;
  gallop.plunges = [
    ...gallop.plunges.filter(({ time }) => time < PLUNGE.ticks),
    ...game.summons.filter(isHere).map(({ x, y }) => ({ x, y, time: 0 })),
  ];
  game.summons = game.summons.filter((summon) => !isHere(summon));
}
