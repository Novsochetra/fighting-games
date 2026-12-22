export const seededBetween = ([least, most], seed) => least + (seed % (most - least + 1));
