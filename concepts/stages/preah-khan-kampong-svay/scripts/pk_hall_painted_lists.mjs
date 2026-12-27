// Every picture that the dress lists of the Fallen Galleries and of the Lily Moat lay, where the game itself lays it:
// `pk_hall_painted_sheet.py` reads this, so a list may be cut into as many files as it needs.
import { existsSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { PREAH_KHAN } from '../../../../apps/web/games/steel-and-dust-2/src/data/backdrops/preah-khan.js';
import { MISSIONS } from '../../../../apps/web/games/steel-and-dust-2/src/data/missions/index.js';
import { placeHanger } from '../../../../apps/web/games/steel-and-dust-2/src/render/tiles/tile-dress.js';
import { pngSize } from '../../../../apps/web/games/steel-and-dust-2/test/support/png-size.js';

const PICTURES = new URL(
  '../../../../apps/web/games/steel-and-dust-2/assets/backdrops/preah-khan/',
  import.meta.url,
);
const ZONES = ['The Fallen Galleries', 'The Lily Moat'];

const { terrain, zones } = MISSIONS.find(({ theme }) => theme === 'preahKhan');
const [galleries, moat] = ZONES.map((label) => zones.find((zone) => zone.label === label));

// one that plays is laid by its first frame
function artOf([name, piece]) {
  const path = fileURLToPath(new URL(`${piece.file}.png`, PICTURES));

  return [name, { ...piece, ready: true, image: existsSync(path) ? pngSize(path) : null }];
}

const pieces = Object.fromEntries(
  Object.entries(PREAH_KHAN.dress)
    .map(artOf)
    .filter(([, { image }]) => image),
);

const placedIn = ({ tiles }) =>
  tiles.dress
    .filter(({ name }) => pieces[name])
    .map((dress) =>
      placeHanger(dress, { terrain, masses: [...tiles.blocks, ...tiles.hollows], pieces }),
    )
    .filter(Boolean)
    .map(({ art, left, top, behind }) => ({
      ...{ file: art.file, offset: left - galleries.left, row: top },
      behind,
    }));

const without = [galleries, moat]
  .flatMap(({ tiles }) => tiles.dress.map(({ name }) => name))
  .filter((name) => !pieces[name]);

console.log(JSON.stringify({ laid: [galleries, moat].flatMap(placedIn), without }));
