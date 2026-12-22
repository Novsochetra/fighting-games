import { paletteOf } from '../colors.js';

// Every pixel of this world is one of these 80 colours, or a dither of two.
export const frozenPalette = paletteOf(`
  #ffffff #fffadb #ffdb73 #fc9e3d #d95233 #733045 #3d2e4d #ed6b38
  #b39ea8 #80708a #594f6e #ede3e0 #c7bdcc #9991b3 #12162e #fff1c4
  #9fe6ea #4cbfcc #1d93ac #137c9c #0f5f84 #0d466e #0b3059 #a8c6ea
  #7b83bd #959ed2 #b1b8e2 #ccd0ee #e4e2f4 #f3f1f9 #fff9ee #0f3488
  #1a479e #2559b6 #3a70cc #5488de #2b2127 #41312f #5c4742 #7c6458
  #a08776 #c9dcf3 #16353f #2a565c #1f63c4 #3a93dc #7fe0b4 #58bfae
  #e0ecfb #1c171f #222644 #253963 #403e4c #3c4569 #1e4c81 #3e5384
  #63585b #445e9d #196d99 #576781 #506cb1 #60799b #597acb #3d89c2
  #7d899b #449bb6 #7291ea #629fd8 #4eabbf #80a2fb #77b0d2 #96b1e8
  #adb2be #83c2d0 #61d4ec #9fd0cf #cccbc5 #badebf #e4d7bd #dce7b1
`);
