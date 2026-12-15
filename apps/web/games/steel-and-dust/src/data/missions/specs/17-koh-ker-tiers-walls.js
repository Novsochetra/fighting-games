import { inWall, rideJoint } from './17-koh-ker-walls.js';

export const TIERS_WALLS = [
  // a fig tree up through the painted wall's top line over the scaffolds
  [396, 'giant-tree', 'behind'],
  // vines swaying under the tunnel's roof slab, grit trickling from the scaffold decks
  [500, 'tr-vine', 'hang'],
  [522, 'tr-vine', 'hang'],
  [316, 'grit', 'hang'],
  [926, 'grit', 'hang'],
  // the hoist's shaft hands over to the terrace's wall four courses under the landing's walk line
  ...rideJoint('ride-cornice-tier', -48, [
    [-96, 16],
    [-32, 16],
    [32, 16],
    [96, 16],
    [160, 32],
    [224, 24],
    [288, 16],
    [352, 8],
  ]),
  ...inWall('tier-niche', [
    [760, 44],
    [980, 44],
  ]),
  // the looted wall: sockets pried out to the red core, a crowbar left in a joint, lichen under
  // the cornices, fig roots over a lip, geckos
  ...inWall('tier-socket-a', [
    [610, 34],
    [950, 30],
  ]),
  ...inWall('tier-socket-b', [
    [770, 50],
    [1100, 66],
  ]),
  ...inWall('tier-crowbar', [
    [628, 30],
    [790, 46],
  ]),
  ...inWall('tier-lichen-a', [
    [580, 30],
    [860, 30],
    [1060, 30],
  ]),
  ...inWall('tier-lichen-b', [
    [740, 30],
    [980, 66],
    [1120, 30],
  ]),
  ...inWall('tier-figroots-a', [[590, 2]]),
  ...inWall('wall-crack-a', [[740, 70]]),
  ...inWall('wall-crack-b', [[1090, 84]]),
];
