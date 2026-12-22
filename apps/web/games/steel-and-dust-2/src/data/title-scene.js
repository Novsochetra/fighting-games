// the title's painting of Ta Prohm at first light and the life laid over it, one set for each
// painting the page shows, every place in the painting's own pixels and drawn in this order. The
// shared air effects only draw inside one 384x216 view, so one meant for lower down the tall
// painting carries `shiftY`, the painting row its own top row lies on
const LANDSCAPE = {
  painting: 'assets/ui/select/bg-landscape.png',
  width: 384,
  height: 216,
  effects: [
    {
      kind: 'ripple',
      top: 158,
      bottom: 206,
      reach: 1.6,
      areas: [
        { left: 60, right: 340, top: 158, bottom: 165 },
        { left: 74, right: 322, top: 165, bottom: 174 },
        { left: 86, right: 302, top: 174, bottom: 190 },
        { left: 108, right: 274, top: 190, bottom: 200 },
        { left: 140, right: 254, top: 200, bottom: 206 },
      ],
    },
    {
      kind: 'sway',
      reach: 1.6,
      crowns: [
        { left: 96, right: 210, top: 2, bottom: 48, hangs: true },
        { left: 70, right: 95, top: 16, bottom: 60, hangs: true },
        { left: 214, right: 274, top: 0, bottom: 14, hangs: true },
        { left: 96, right: 140, top: 50, bottom: 78 },
        { left: 162, right: 196, top: 50, bottom: 70 },
        { left: 0, right: 25, top: 134, bottom: 156 },
        { left: 0, right: 40, top: 156, bottom: 176 },
        { left: 26, right: 62, top: 198, bottom: 216 },
        { left: 340, right: 383, top: 170, bottom: 200 },
      ],
    },
    { kind: 'mist', y: 128, height: 30, strength: 0.35 },
    {
      kind: 'beams',
      slope: 0.82,
      alpha: 0.2,
      beams: [
        { x: 276, y: 2, width: 7, length: 74 },
        { x: 292, y: 4, width: 12, length: 112 },
        { x: 312, y: 14, width: 8, length: 120 },
      ],
    },
    { kind: 'sunGlow', x: 306, y: 6, radius: 5 },
    {
      kind: 'lamps',
      lamps: [
        { x: 63, y: 173 },
        { x: 333, y: 173 },
        { x: 290, y: 132 },
      ],
    },
    {
      kind: 'drips',
      every: 520,
      drips: [
        { x: 134, y: 184, from: 48 },
        { x: 178, y: 172, from: 44 },
        { x: 236, y: 194, from: 14 },
        { x: 112, y: 166, from: 50 },
      ],
    },
    { kind: 'glints', count: 14, top: 160, bottom: 198, left: 110, span: 180 },
    { kind: 'birds', period: 1500, y: 30 },
    { kind: 'butterflies', count: 2, top: 96, bottom: 164 },
    { kind: 'motes', count: 16, top: 10, bottom: 150 },
    { kind: 'fireflies', count: 8, top: 150, bottom: 212 },
    { kind: 'leaves', count: 5, wind: -0.12, shapes: true },
  ],
};

// the tall painting is only 216 wide, so about half of what the shared effects spread over a
// 384 wide view lands on it
const PORTRAIT = {
  painting: 'assets/ui/select/bg-portrait.png',
  width: 216,
  height: 468,
  effects: [
    {
      kind: 'ripple',
      top: 268,
      bottom: 396,
      reach: 1.6,
      areas: [
        { left: 12, right: 204, top: 268, bottom: 286 },
        { left: 28, right: 202, top: 286, bottom: 326 },
        { left: 40, right: 190, top: 326, bottom: 362 },
        { left: 54, right: 166, top: 362, bottom: 380 },
        { left: 68, right: 148, top: 380, bottom: 396 },
      ],
    },
    {
      kind: 'sway',
      reach: 1.6,
      crowns: [
        { left: 74, right: 134, top: 38, bottom: 78, hangs: true },
        { left: 136, right: 177, top: 28, bottom: 62, hangs: true },
        { left: 44, right: 73, top: 50, bottom: 104, hangs: true },
        { left: 26, right: 38, top: 96, bottom: 156, hangs: true },
        { left: 38, right: 80, top: 126, bottom: 156 },
        { left: 0, right: 24, top: 316, bottom: 350 },
        { left: 0, right: 26, top: 350, bottom: 378 },
        { left: 180, right: 216, top: 402, bottom: 440 },
        { left: 0, right: 60, top: 420, bottom: 460 },
      ],
    },
    { kind: 'mist', y: 24, height: 32, strength: 0.35, shiftY: 210 },
    {
      kind: 'beams',
      slope: 0.88,
      alpha: 0.2,
      beams: [
        { x: 146, y: 46, width: 8, length: 96 },
        { x: 160, y: 50, width: 13, length: 150 },
        { x: 178, y: 78, width: 9, length: 160 },
      ],
    },
    { kind: 'sunGlow', x: 172, y: 38, radius: 5 },
    {
      kind: 'lamps',
      lamps: [
        { x: 37, y: 373 },
        { x: 180, y: 373 },
        { x: 159, y: 239 },
      ],
    },
    {
      kind: 'drips',
      every: 520,
      drips: [
        { x: 62, y: 318, from: 100 },
        { x: 104, y: 346, from: 76 },
        { x: 132, y: 296, from: 60 },
        { x: 88, y: 380, from: 70 },
      ],
    },
    { kind: 'glints', count: 12, top: 20, bottom: 130, left: 40, span: 150, shiftY: 256 },
    { kind: 'birds', period: 1500, y: 92 },
    { kind: 'butterflies', count: 4, top: 20, bottom: 110, shiftY: 180 },
    { kind: 'motes', count: 20, top: 40, bottom: 200 },
    { kind: 'fireflies', count: 12, top: 90, bottom: 206, shiftY: 256 },
    { kind: 'leaves', count: 7, wind: -0.12, shapes: true, shiftY: 100 },
  ],
};

export const TITLE_SCENES = { landscape: LANDSCAPE, portrait: PORTRAIT };
