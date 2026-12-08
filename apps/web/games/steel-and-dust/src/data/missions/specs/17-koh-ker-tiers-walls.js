import { band, inWall, piers } from './17-koh-ker-walls.js';

// the honey walls of the terraces: kerb bands, piers (the landing's two make it a bastion),
// niches and cracks
export const TIERS_WALLS = [
  ...band('tier-string', [0, 352], 20),
  ...[26, 60].flatMap((below) =>
    [
      [720, 832],
      [896, 1152],
    ].flatMap((run) => band('tier-string', run, below)),
  ),
  ...piers('tier-buttress', 80, [740, 800, 930, 1030, 1130, 836, 880]),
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
