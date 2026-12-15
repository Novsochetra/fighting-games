import { applyOps, specFingerprint } from './spec-ops.js';

// the edits made on the tour and not saved yet: each mission's spec as edited, and the steps that
// made it, in order, each one thing the user did (a drag, a nudge, a delete), so Undo takes back
// one at a time across every mission
export function createEditSession(originals) {
  return { originals, working: new Map(), steps: [], undone: [] };
}

export function specOf(session, mission) {
  return session.working.get(mission) ?? session.originals[mission];
}

export function record(session, { mission, ops, label }) {
  const before = specOf(session, mission);
  session.working.set(mission, applyOps(before, ops));
  session.steps.push({ mission, ops, label, before });
  session.undone = [];

  return specOf(session, mission);
}

export function undo(session) {
  const step = session.steps.pop();
  if (step) {
    session.working.set(step.mission, step.before);
    session.undone.push(step);
  }

  return step ?? null;
}

export function redo(session) {
  const step = session.undone.pop();
  if (step) {
    session.working.set(step.mission, applyOps(step.before, step.ops));
    session.steps.push(step);
  }

  return step ?? null;
}

export function changedMissions(session) {
  return [...new Set(session.steps.map((step) => step.mission))];
}

export function stepsOf(session, mission) {
  return session.steps.filter((step) => step.mission === mission);
}

export function saveRequest(session, mission) {
  return {
    mission,
    base: specFingerprint(session.originals[mission]),
    ops: stepsOf(session, mission).flatMap((step) => step.ops),
  };
}

export function forget(session, mission) {
  session.steps = session.steps.filter((step) => step.mission !== mission);
  session.undone = session.undone.filter((step) => step.mission !== mission);
  session.working.delete(mission);
}

// kept in the tab while the tour reloads (after a save, or by accident): the steps of each mission
// with the fingerprint of the spec they were made on
export function storedSteps(session) {
  return changedMissions(session).map((mission) => ({
    mission,
    base: specFingerprint(session.originals[mission]),
    steps: stepsOf(session, mission).map(({ ops, label }) => ({ ops, label })),
  }));
}

// a mission's kept steps come back only onto the very spec they were made on; the missions whose
// files have changed since are given back, so the tour can say their edits are gone
export function restoreSteps(session, stored) {
  const lost = [];
  for (const { mission, base, steps } of stored) {
    const spec = session.originals[mission];
    if (!spec || specFingerprint(spec) !== base) {
      lost.push(mission);
      continue;
    }

    try {
      steps.forEach(({ ops, label }) => record(session, { mission, ops, label }));
    } catch {
      forget(session, mission);
      lost.push(mission);
    }
  }

  return lost;
}
