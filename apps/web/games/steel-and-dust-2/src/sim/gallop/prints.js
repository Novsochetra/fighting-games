// rings and spray on the water: they stay where they were thrown up, so they fall back as the
// scenery does
const PRINT_TICKS = 44;

export function addPrint(gallop, print) {
  gallop.prints.push({ time: 0, facing: 1, ...print });
}

export function updatePrints(gallop, passed) {
  gallop.struck += 1;
  for (const print of gallop.prints) {
    print.time += 1;
    print.x -= passed;
  }

  gallop.prints = gallop.prints.filter(({ time }) => time < PRINT_TICKS);
}
