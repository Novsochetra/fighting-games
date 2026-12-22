import { paletteOf } from '../colors.js';

// Every pixel of this world is one of these 80 colours, or a dither of two.
export const tropicalPalette = paletteOf(`
  #ffffff #fffadb #ffdb73 #fc9e3d #d95233 #733045 #3d2e4d #ed6b38
  #b39ea8 #80708a #594f6e #ede3e0 #c7bdcc #9991b3 #12162e #c8f7e4
  #7feade #33d3d4 #12b0cc #0d84b8 #0c5e9e #0b4482 #9ccfe4 #7fa3cb
  #9cbcdc #bcd5ea #d9e8f4 #ecf4fa #223440 #1b423a #334655 #1e4f40
  #504b43 #255b41 #3e5867 #2d6746 #5f5f52 #33733f #4a6b78 #1971ab
  #4b7a5d #3f803f #9f5a47 #77705a #667b83 #448f42 #ac5c8a #348899
  #8d8062 #5c9074 #6d9046 #2391c6 #4fa043 #7c9293 #319eae #359fd2
  #7da348 #a4946d #75a682 #62b444 #49b1af #4aaee3 #8caca9 #94b451
  #b6ab81 #2ac1d9 #6bc2b4 #63bcee #79cc46 #a4c0b0 #aac856 #79caee
  #d4c28e #66dbdb #bbd4c2 #b3e751 #a9ddef #bce7e6 #d6eff2 #f4f2de
`);
