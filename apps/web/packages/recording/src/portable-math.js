// Apple's arm64 and x64 round the last bit of these differently, and a run recorded on one must play
// the same on the other. Cut down to a float's precision, the two give one number all but once in
// millions.
const INEXACT = ['sin', 'cos', 'tan', 'asin', 'acos', 'atan', 'atan2', 'exp', 'pow', 'hypot'];

export function withPortableMath(work) {
  const native = INEXACT.map((name) => [name, Math[name]]);
  for (const [name, exact] of native) {
    Math[name] = (...numbers) => Math.fround(exact(...numbers));
  }

  try {
    return work();
  } finally {
    for (const [name, exact] of native) {
      Math[name] = exact;
    }
  }
}
