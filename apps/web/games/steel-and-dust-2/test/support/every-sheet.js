import { requestSheet } from '../../src/render/load-sheets.js';

// the sheets one road alone draws come only with that road: here they are asked for beside the others
export function withEverySheet(sheets) {
  Object.keys(sheets.files).forEach((name) => requestSheet(sheets, name));

  return sheets;
}
