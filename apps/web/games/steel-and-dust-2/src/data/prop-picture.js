// the picture of a plank or a fence in its road's set (LAKE_PROP_SETS), by the look it asks for
export const propPicture = (names, prop, { look }) => names.looks?.[look] ?? names[prop];
