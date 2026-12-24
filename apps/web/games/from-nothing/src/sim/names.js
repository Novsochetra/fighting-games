import { Rng } from './core.js';
const A = [
  'Ae',
  'Bo',
  'Cy',
  'Dra',
  'El',
  'Fen',
  'Ga',
  'Ho',
  'Ix',
  'Ju',
  'Ka',
  'Lu',
  'Mo',
  'Ny',
  'Or',
  'Pha',
  'Qui',
  'Ro',
  'Sa',
  'Tha',
  'Ul',
  'Ve',
  'Wo',
  'Xe',
  'Yr',
  'Zo',
];
const B = ['la', 'ri', 'mo', 'ne', 'tha', 'vi', 'do', 'ru', 'se', 'ka', 'li', 'zu', 'ba', 'phe'];
const C = ['ra', 'nis', 'dor', 'th', 'mir', 'lon', 'va', 'x', 'ria', 'sk', 'len', 'ta'];
const BEAST = ['don', 'saur', 'pod', 'mys', 'ceros', 'therium', 'gale', 'lops', 'rax', 'cetus'];
const TREE = ['phyllum', 'dendron', 'flora', 'spora', 'cladus', 'folia', 'thallus', 'carpa'];

export function placeName(...keys) {
  const r = new Rng(9001, ...keys);

  return r.pick(A) + (r.next() < 0.6 ? r.pick(B) : '') + r.pick(C);
}

export function speciesName(kind, id, genes, ...keys) {
  const r = new Rng(4242, id, ...keys);
  const root = r.pick(A) + r.pick(B);
  let tail;
  if (kind === 'plant') {
    tail = genes[8] < 0.5 ? r.pick(['alga', 'kelpa', 'wrack']) : r.pick(TREE);
  } else if (genes[8] > 0.55) {
    tail = r.pick(['pteryx', 'ornis', 'ptera']);
  } else if (genes[7] < 0.4) {
    tail = r.pick(['ichthys', 'pisca', 'natans']);
  } else {
    tail = genes[3] > 0.6 ? r.pick(['raptor', 'venator', 'felis', 'rax']) : r.pick(BEAST);
  }

  return root + tail;
}
