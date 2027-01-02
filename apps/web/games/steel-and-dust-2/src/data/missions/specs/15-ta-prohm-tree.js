// the court of the Great Tree, one fixed picture: the trunk comes down onto the roots in three
// hops, a stone face carved in the wall watches, and the Siege Brute comes down on the paving
export const GREAT_TREE = {
  boss: 'siegeBrute',
  label: 'The Great Tree',
  scene: 'tree',
  tiles: 'tpTree',
  // the altar's paving, a slab the roots have lifted where he comes down, and the door's plinth
  ground: [
    [-300, 48],
    [56, 48],
    [56, 32],
    [72, 32],
    [72, 16],
    [88, 16],
    [88, 0],
    [144, 0],
    [144, 8],
    [288, 8],
    [288, 16],
    [384, 16],
  ],
  platforms: [
    { at: 120, width: 48, top: 32, kind: 'rootArch' },
    { at: 296, width: 48, top: 48, kind: 'tile' },
  ],
  dress: [
    // it stands on the court's own floor, behind the trunk's end
    [20, 'court-tower', 'behind', -34],
    [119, 'face', 35],
    [112, 'altar'],
    [182, 'taken-helmet'],
    [252, 'taken-crate'],
    [336, 'root-hill'],
    [300, 'taken-saw'],
  ],
  breakables: [[150, 'jar']],
};
