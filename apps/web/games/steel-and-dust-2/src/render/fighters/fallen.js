// whoever lies on dry plates of a bed he fell on (bed-fall.js), till he leaps off them
export const fallenOnPlates = ({ fighters }) =>
  fighters.filter(({ fallen }) => fallen?.onPlates && !fallen.leap);
