import { WATER_PIECES } from './banteay-chhmar-dress-water.js';
import { BARAY_PIECES } from './banteay-chhmar-dress-baray.js';
import { CAUSEWAY_PIECES } from './banteay-chhmar-dress-causeway.js';
import { CAUSEWAY_MORE_PIECES } from './banteay-chhmar-dress-causeway-more.js';
import { GALLERY_PIECES } from './banteay-chhmar-dress-gallery.js';
import { GALLERY_MORE_PIECES } from './banteay-chhmar-dress-gallery-more.js';
import { HEART_PIECES } from './banteay-chhmar-dress-heart.js';
import { MOAT_PIECES } from './banteay-chhmar-dress-moat.js';
import { SANCTUARY_PIECES } from './banteay-chhmar-dress-sanctuary.js';
import { YARD_PIECES } from './banteay-chhmar-dress-yard.js';
import { ZONE_BARAY_PIECES } from './banteay-chhmar-dress-zone-baray.js';
import { BC_INCLINE_DRESS } from './banteay-chhmar-incline.js';
import { BC_ROPEWAY_DRESS } from './banteay-chhmar-ropeway.js';

// any zone may set any of them
export const BANTEAY_CHHMAR_DRESS = {
  ...WATER_PIECES,
  ...BARAY_PIECES,
  ...ZONE_BARAY_PIECES,
  ...CAUSEWAY_PIECES,
  ...CAUSEWAY_MORE_PIECES,
  ...MOAT_PIECES,
  ...GALLERY_PIECES,
  ...GALLERY_MORE_PIECES,
  ...YARD_PIECES,
  ...HEART_PIECES,
  ...SANCTUARY_PIECES,
  ...BC_ROPEWAY_DRESS,
  ...BC_INCLINE_DRESS,
};
