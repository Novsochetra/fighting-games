// node tools/painted_boxes.js
// writes where each layer of a Steel & Dust 2 road is painted, a file a road; run it after a layer
// or its picture changes, then `npm run format`
import { mkdirSync, rmSync, writeFileSync } from 'node:fs';
import { paintedBoxes } from '../apps/web/games/steel-and-dust-2/test/support/painted-boxes.js';

const DIRECTORY = new URL(
  '../apps/web/games/steel-and-dust-2/src/data/backdrops/painted-boxes/',
  import.meta.url,
);
const NOTE = '// written by tools/painted_boxes.js\n';

const constantOf = (folder) => `${folder.replaceAll('-', '_').toUpperCase()}_BOXES`;

function writeRoad([folder, boxes]) {
  const lines = Object.entries(boxes).map(([name, box]) => `'${name}': [${box.join(', ')}],\n`);
  const code = `${NOTE}export const ${constantOf(folder)} = {\n${lines.join('')}};\n`;
  writeFileSync(new URL(`${folder}.js`, DIRECTORY), code);
}

function writeIndex(folders) {
  const imports = folders.map(
    (folder) => `import { ${constantOf(folder)} } from './${folder}.js';\n`,
  );
  const entries = folders.map((folder) => `'${folder}': ${constantOf(folder)},\n`);
  const why = "// the painted part of each layer's picture, [x, y, width, height]\n";
  const code = `${NOTE}${imports.join('')}\n${why}export const PAINTED_BOXES = {\n${entries.join('')}};\n`;
  writeFileSync(new URL('index.js', DIRECTORY), code);
}

const roads = Object.entries(paintedBoxes());
rmSync(DIRECTORY, { recursive: true, force: true });
mkdirSync(DIRECTORY);
roads.forEach(writeRoad);
writeIndex(roads.map(([folder]) => folder));
