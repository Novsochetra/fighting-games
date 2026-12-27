// a blown leaf, turning: its broad side, its broad side tipped away, its edge, the other side curled over. A blade with its
// tip ahead and its stalk behind: `l` is where the sun lies along it, `b` its own colour, `d` its rib, its stalk and its
// shade
const TEAK = [
  ['...l..', '..lbb.', '.lbdb.', '.bbd..', '.d....'],
  ['..lbb.', 'bbdddd', '..b...'],
  ['.lbb..', 'b...dd'],
  ['bb....', '.dbl..', '..bbdd'],
];
const BAMBOO = [
  ['.....b', '...lb.', '.bdb..', 'db....'],
  ['...lbb', '.bbd..', 'd.....'],
  ['bbbbdd'],
  ['bl...', '.dbb.', '....d'],
];
const FIG = [
  ['..lb.', '.bdbb', '..bdb', '....d'],
  ['.lbb.', 'bbddd'],
  ['.b.', 'bd.', '.bd'],
  ['..bb', '.lbd', 'b.d.'],
];
const SCRAP = [['.lb', 'bd.'], ['bbd'], ['b.', '.d'], ['.b', 'bd']];

export const LEAF_SHAPES = [TEAK, BAMBOO, FIG, SCRAP];
