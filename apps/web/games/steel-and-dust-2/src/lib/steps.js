// work that may be spread over frames is written as a generator; this is for when it cannot wait
export function finishSteps(steps) {
  let step = steps.next();
  while (!step.done) {
    step = steps.next();
  }

  return step.value;
}
