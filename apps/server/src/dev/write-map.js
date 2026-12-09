import { access, writeFile } from 'node:fs/promises';
import path from 'node:path';
import { mapProblems } from '../../../web/packages/map/src/map-problems.js';
import { mapSource } from '../../../web/packages/map/src/map-source.js';

const GAME_ID = /^[a-z0-9]+(-[a-z0-9]+)*$/;
const MAP_FILE = /^[a-z0-9]+(-[a-z0-9]+)*\.js$/;

const refusal = (status, message) => ({ ok: false, status, message });

// only a map the game already has, by name alone, so a save can never write anywhere else
function mapPathOf(gamesRoot, { game, file }) {
  if (!GAME_ID.test(game ?? '') || !MAP_FILE.test(file ?? '')) {
    return null;
  }

  return path.join(gamesRoot, game, 'src', 'data', 'maps', file);
}

// Prettier is a dev tool, as Vite is, so it is imported only when a map is saved
async function formatted(source, filePath) {
  const prettier = await import('prettier');
  const options = await prettier.resolveConfig(filePath);

  return prettier.format(source, { ...options, filepath: filePath });
}

export async function writeMap(gamesRoot, { game, file, map }, format = formatted) {
  const filePath = mapPathOf(gamesRoot, { game, file });
  const exists =
    filePath &&
    (await access(filePath).then(
      () => true,
      () => false,
    ));
  if (!exists) {
    return refusal(404, `${game} has no map ${file}.`);
  }

  const problems = mapProblems(map);
  if (problems.length > 0 || map.kit !== game) {
    return refusal(422, problems[0] ?? `The map is ${map.kit}'s, not ${game}'s.`);
  }

  await writeFile(filePath, await format(mapSource(map), filePath));

  return { ok: true };
}
