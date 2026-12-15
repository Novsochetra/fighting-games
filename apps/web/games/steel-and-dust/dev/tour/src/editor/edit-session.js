import { applyOps, specFingerprint } from './spec-ops.js';

// the edits made on the tour and not saved yet: each document's spec as edited, and the steps that
// made it, in order, each one thing the user did (a drag, a nudge, a delete), so Undo takes back
// one at a time across every document. A document is a mission, by its index, or a road's painted
// backdrop, by its theme's name
export function createEditSession(originals) {
  return { originals, working: new Map(), steps: [], undone: [] };
}

export function specOf(session, doc) {
  return session.working.get(doc) ?? session.originals[doc];
}

export function record(session, { doc, ops, label }) {
  const before = specOf(session, doc);
  session.working.set(doc, applyOps(before, ops));
  session.steps.push({ doc, ops, label, before });
  session.undone = [];

  return specOf(session, doc);
}

export function undo(session) {
  const step = session.steps.pop();
  if (step) {
    session.working.set(step.doc, step.before);
    session.undone.push(step);
  }

  return step ?? null;
}

export function redo(session) {
  const step = session.undone.pop();
  if (step) {
    session.working.set(step.doc, applyOps(step.before, step.ops));
    session.steps.push(step);
  }

  return step ?? null;
}

export function changedDocs(session) {
  return [...new Set(session.steps.map((step) => step.doc))];
}

export function stepsOf(session, doc) {
  return session.steps.filter((step) => step.doc === doc);
}

export function docName(doc) {
  return typeof doc === 'number' ? { mission: doc } : { backdrop: doc };
}

export function saveRequest(session, doc) {
  return {
    ...docName(doc),
    base: specFingerprint(session.originals[doc]),
    ops: stepsOf(session, doc).flatMap((step) => step.ops),
  };
}

export function forget(session, doc) {
  session.steps = session.steps.filter((step) => step.doc !== doc);
  session.undone = session.undone.filter((step) => step.doc !== doc);
  session.working.delete(doc);
}

// kept in the tab while the tour reloads (after a save, or by accident): the steps of each document
// with the fingerprint of the spec they were made on
export function storedSteps(session) {
  return changedDocs(session).map((doc) => ({
    doc,
    base: specFingerprint(session.originals[doc]),
    steps: stepsOf(session, doc).map(({ ops, label }) => ({ ops, label })),
  }));
}

// a document's kept steps come back only onto the very spec they were made on; the documents
// whose files have changed since are given back, so the tour can say their edits are gone
export function restoreSteps(session, stored) {
  const lost = [];
  for (const { doc, base, steps } of stored) {
    const spec = session.originals[doc];
    if (!spec || specFingerprint(spec) !== base) {
      lost.push(doc);
      continue;
    }

    try {
      steps.forEach(({ ops, label }) => record(session, { doc, ops, label }));
    } catch {
      forget(session, doc);
      lost.push(doc);
    }
  }

  return lost;
}
