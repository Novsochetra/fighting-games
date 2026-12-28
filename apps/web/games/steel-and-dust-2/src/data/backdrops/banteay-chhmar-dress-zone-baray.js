import { playing, still } from './banteay-chhmar-dress-make.js';

// the Dry Baray's own: what stands in its hollows and under its bridge, the prow on its cracked clay, the leaning
// tamarind; what moves on one of them (its water, its flames, its silks) is a picture of its own over it, `-live`.
// Made by concepts/stages/banteay-chhmar/scripts/bc_zone_baray.py
export const ZONE_BARAY_PIECES = {
  ...still('bz-dike-arch bz-prow bz-outlet bz-culvert bz-conduit bz-store bz-buried', {
    behind: true,
  }),
  ...still('bz-tamarind', { sink: 9 }),
  ...playing('bz-prow-live', 4, 18),
  ...playing('bz-outlet-live', 4, 8, { lit: [[9, 25]] }),
  ...playing('bz-culvert-live', 4, 6, { lit: [[26, 33]] }),
  ...playing('bz-conduit-live', 4, 5),
  ...playing('bz-store-live', 4, 8, { lit: [[37, 16]] }),
};
