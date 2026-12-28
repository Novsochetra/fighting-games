import { BANTEAY_CHHMAR_ECLIPSE } from './banteay-chhmar-eclipse.js';

// a gold country morning that walks into an eclipse: laterite red, then silver, pewter, steel and
// deep teal, a bronze rim, and full day again. Shade is a slate-teal, never black and never plum
export const BANTEAY_CHHMAR = {
  ground: {
    sand: '#c8a070',
    rock: '#6c6a5e',
    grass: '#8a8a4a',
    rim: '#f4e4b8',
    // what each kit's deep ground darkens to, and the paler tone of its back walls
    kitShades: {
      bcBaray: '#24302e',
      bcBed: '#2e3a38',
      bcCause: '#1e3a40',
      bcGallery: '#24383c',
      bcYard: '#263844',
      bcHeart: '#163438',
      bcSanct: '#24484e',
      bcBarayBack: '#7c8076',
      bcBedBack: '#7c8076',
      bcCauseBack: '#708a88',
      bcGalleryBack: '#8ea09a',
      bcYardBack: '#8c9aa0',
      bcHeartBack: '#64948e',
      bcSanctBack: '#7c9488',
    },
  },
  // its own front layers stand before the fighters
  foreground: 'none',
  clearPools: true,
  debris: ['#a8482c', '#c8a070', '#8a8a4a', '#e0c890'],
  ambient: {
    glints: ['#fff6d4', '#ffe29a', '#c8e8e4'],
    mote: '#fff4d0',
    bird: '#3c4e50',
    leaves: ['#a8a054', '#d0b05c', '#7c844a', '#c88a48'],
    fireflies: ['#f4f0a0', '#c8d868'],
    // straw, shade, brim edge
    hat: ['#d8bc78', '#9a7e48', '#23363a'],
  },
  pool: { body: '#2a7c80', line: '#c0e8e0', glint: '#fff6d4' },
  eclipse: BANTEAY_CHHMAR_ECLIPSE,
  tints: {
    teal: '#a4c8c8',
    bronze: '#ffd8a8',
  },
  ride: {
    glow: '#d8a050',
    core: '#f0c070',
    ring: '#ffd884',
    mote: '#fff4d0',
    arrow: '#ffd070',
    arrowEdge: '#23363a',
    rope: '#a88c58',
    ropeEdge: '#3a3a2c',
    shaft: '#143438',
    crack: '#143438',
    dust: '#d8c090',
    wash: '#1c3a40',
    daylight: '#fff4d0',
  },
};
