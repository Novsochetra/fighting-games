import { readFile } from 'node:fs/promises';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
import { parseSource } from './source-tree.js';

const MISSIONS_FOLDER = ['src', 'data', 'missions'];
const SPECS_LIST = 'MISSION_SPECS';

function importsOf(ts, tree) {
  return tree.statements.filter(
    (statement) =>
      (ts.isImportDeclaration(statement) || ts.isExportDeclaration(statement)) &&
      statement.moduleSpecifier &&
      ts.isStringLiteral(statement.moduleSpecifier),
  );
}

function specsListOf(ts, tree) {
  for (const statement of tree.statements) {
    const declaration = ts.isVariableStatement(statement)
      ? statement.declarationList.declarations.find((item) => item.name.text === SPECS_LIST)
      : null;
    if (declaration?.initializer && ts.isArrayLiteralExpression(declaration.initializer)) {
      return declaration.initializer.elements.map((element) => element.getText(tree));
    }
  }

  return null;
}

function importedNames(ts, tree) {
  const names = new Map();
  for (const statement of importsOf(ts, tree)) {
    const bindings = statement.importClause?.namedBindings;
    for (const item of bindings && ts.isNamedImports(bindings) ? bindings.elements : []) {
      names.set(item.name.text, {
        specifier: statement.moduleSpecifier.text,
        exported: (item.propertyName ?? item.name).text,
      });
    }
  }

  return names;
}

// a mission's spec is the export its game's missions/index.js lists at its place in MISSION_SPECS
export async function findMissionSpec(ts, { gamesRoot, game, mission }) {
  const folder = path.join(gamesRoot, game, ...MISSIONS_FOLDER);
  const indexFile = path.join(folder, 'index.js');
  const text = await readFile(indexFile, 'utf8').catch(() => null);
  const tree = text === null ? null : parseSource(ts, indexFile, text);
  const list = tree && specsListOf(ts, tree);
  const name = list?.[mission];
  const source = name && importedNames(ts, tree).get(name);
  if (!source?.specifier.startsWith('./')) {
    return null;
  }

  return { file: path.join(folder, source.specifier), exportName: source.exported };
}

// the files a mission is written in: its spec's file and those it takes parts from in the same
// folder, each with the imports that reach outside the folder (helpers no edit changes)
export async function readMissionFiles(ts, specFile) {
  const folder = path.dirname(specFile);
  const files = new Map();
  const waiting = [specFile];
  while (waiting.length) {
    const file = waiting.pop();
    if (!files.has(file)) {
      const text = await readFile(file, 'utf8');
      files.set(file, text);
      waiting.push(...sameFolderImports(ts, { file, text, folder }));
    }
  }

  return { folder, files };
}

function sameFolderImports(ts, { file, text, folder }) {
  return importsOf(ts, parseSource(ts, file, text))
    .map((statement) => statement.moduleSpecifier.text)
    .filter((specifier) => specifier.startsWith('.'))
    .map((specifier) => path.resolve(path.dirname(file), specifier))
    .filter((target) => path.dirname(target) === folder);
}

// a copy of a mission file in another folder reaches the helpers outside its own folder by their
// full address, and its own folder's files by the same names beside it
export function withOutsideImportsPinned(ts, { file, text }) {
  const tree = parseSource(ts, file, text);
  const pins = importsOf(ts, tree)
    .map((statement) => statement.moduleSpecifier)
    .filter((specifier) => specifier.text.startsWith('.'))
    .map((specifier) => ({ specifier, target: path.resolve(path.dirname(file), specifier.text) }))
    .filter(({ target }) => path.dirname(target) !== path.dirname(file));

  return pins.reduceRight(
    (pinned, { specifier, target }) =>
      pinned.slice(0, specifier.getStart(tree)) +
      JSON.stringify(pathToFileURL(target).href) +
      pinned.slice(specifier.end),
    text,
  );
}
