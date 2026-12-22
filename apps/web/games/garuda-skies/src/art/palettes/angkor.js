import { paletteOf } from '../colors.js';

// Every pixel of this world is one of these 80 colours, or a dither of two.
export const angkorPalette = paletteOf(`
  #ffffff #fffadb #ffdb73 #fc9e3d #d95233 #733045 #3d2e4d #ed6b38
  #b39ea8 #80708a #594f6e #ede3e0 #c7bdcc #9991b3 #2a1a2e #ffe59c
  #fffdf0 #c4e8c8 #7accba #3cada8 #52b0b6 #acb2d0 #dcb6c4 #fabd9c
  #ffeeb4 #fbe8c4 #b3a9d0 #8c86be #a897cd #c0a6d1 #d9b1cc #f2bfc4
  #ffcfa6 #1f2d31 #352d3b #273a36 #33443d #2a492f #494051 #3d503e
  #315930 #50524f #724a3a #4a5c3d #3a6832 #596154 #556b3f #6d5f6b
  #716440 #467734 #9a583b #6e7063 #69763f #558438 #8c7144 #6e8162
  #7e823e #63903b #a2755e #877f7a #848c66 #a97e41 #91913f #739f40
  #998f86 #ba8866 #939a68 #bc9141 #a8a141 #85af3c #ac9f80 #94b46c
  #d19c69 #caae45 #c3ad90 #a9c53f #aec982 #dfb682 #e6c341 #f1c6af
`);
