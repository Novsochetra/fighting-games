// the mission files are read as a syntax tree, so an edit lands on the one number, entry or field
// the spec got its value from. TypeScript's parser reads plain JS too; it is a dev tool, as Vite
// is, so it is imported only when a scene edit is saved
let parser = null;

export async function loadParser() {
  parser ??= (await import('typescript')).default;

  return parser;
}

export function parseSource(ts, file, text) {
  return ts.createSourceFile(file, text, ts.ScriptTarget.Latest, true, ts.ScriptKind.JS);
}

export function eachNode(ts, root, visit) {
  const walk = (node) => {
    visit(node);
    ts.forEachChild(node, walk);
  };

  walk(root);
}

// a number written in the source, `-64` among them: a minus before a number is part of it
export function numberOf(ts, node) {
  if (ts.isNumericLiteral(node)) {
    const parent = node.parent;
    const negated =
      parent && ts.isPrefixUnaryExpression(parent) && parent.operator === ts.SyntaxKind.MinusToken;

    return negated ? null : Number(node.text);
  }

  if (
    ts.isPrefixUnaryExpression(node) &&
    node.operator === ts.SyntaxKind.MinusToken &&
    ts.isNumericLiteral(node.operand)
  ) {
    return -Number(node.operand.text);
  }

  return null;
}

export function numbersIn(ts, root, value) {
  const found = [];
  eachNode(ts, root, (node) => {
    if (numberOf(ts, node) === value) {
      found.push(node);
    }
  });

  return found;
}

export function stringsIn(ts, root) {
  const found = [];
  eachNode(ts, root, (node) => {
    if (ts.isStringLiteral(node) || ts.isNoSubstitutionTemplateLiteral(node)) {
      found.push(node.text);
    }
  });

  return found;
}

export function sourceOf(value) {
  if (typeof value === 'string') {
    return `'${value.replaceAll('\\', '\\\\').replaceAll("'", "\\'")}'`;
  }

  return JSON.stringify(value);
}

// a removed element takes the spaces after its comma with it, so no double space is left
export function pastSpaces(text, at) {
  return at + /^[ \t]*/.exec(text.slice(at))[0].length;
}

// where an element of a list ends, its comma included, past any space or comment before the comma
export function endWithComma(text, end) {
  const rest = /^(?:\s|\/\/[^\n]*\n|\/\*[\s\S]*?\*\/)*,/.exec(text.slice(end));

  return rest ? end + rest[0].length : end;
}
