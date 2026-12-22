import {
  applyOp,
  entryAt,
} from '../../../../web/games/steel-and-dust-2/dev/tour/src/editor/spec-ops.js';
import { candidatePatches } from './candidates.js';
import { namesOf } from './entry-shape.js';
import { parseSource } from './source-tree.js';
import { sameSpec } from './workbench.js';

// the likeliest few are tried first, then the rest; a number written hundreds of times is not one
// an edit can be found by
const FIRST_ROUND = 6;
const MOST_TRIES = 300;

const refusal = (status, message) => ({ ok: false, status, message });

function describe(op, entry) {
  const name = namesOf(entry)[0];
  if (op.at) {
    return `${name ?? 'the entry'} at ${op.at.join('/')}`;
  }

  const what = name ? `${name} (${op.list} ${op.index + 1})` : `${op.list} ${op.index + 1}`;

  return `${what} in zone ${op.zone + 1}`;
}

const patched = (text, { start, end, text: put }) => text.slice(0, start) + put + text.slice(end);

function rounds(patches) {
  const tried = patches.slice(0, MOST_TRIES);

  return [tried.slice(0, FIRST_ROUND), tried.slice(FIRST_ROUND)].filter((round) => round.length);
}

function expectedAfter(spec, op) {
  try {
    return { ok: true, spec: applyOp(spec, op) };
  } catch (error) {
    return refusal(422, error.message);
  }
}

// one step of an edit, made on the files as the steps before it left them: of the changes that might
// make it, the first that makes the spec exactly what the step makes it, and nothing else, is kept
export async function applyStep(ts, { bench, texts, spec, op }) {
  const entry = entryAt(spec, op);
  const expected =
    entry === undefined ? refusal(409, 'That entry is not there.') : expectedAfter(spec, op);
  if (!expected.ok) {
    return expected;
  }

  const sources = new Map(
    [...texts].map(([file, text]) => [file, { text, tree: parseSource(ts, file, text) }]),
  );
  for (const round of rounds(candidatePatches(ts, { sources, entry, op }))) {
    const variants = round.map((patch) =>
      new Map(texts).set(patch.file, patched(texts.get(patch.file), patch)),
    );
    const specs = await bench.evaluate(variants);
    const hit = specs.findIndex((tried) => tried && sameSpec(tried, expected.spec));
    if (hit >= 0) {
      return { ok: true, texts: variants[hit], spec: expected.spec };
    }
  }

  return refusal(
    422,
    `${describe(op, entry)} is worked out in code (a row of stones, a loop), not written as one ` +
      'entry, so the tour cannot change it. Change it in the mission file instead.',
  );
}
