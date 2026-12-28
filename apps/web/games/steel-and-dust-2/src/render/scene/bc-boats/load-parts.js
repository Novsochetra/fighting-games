// the stone boats' own pictures besides their hulls: none of them is a kind of boat
const PARTS = {
  glow: 'bc-warboat-glow.png',
  canopy: 'bc-warboat-canopy.png',
  lamp: 'bc-warboat-lamp.png',
  oar: 'bc-warboat-oar.png',
  panel: 'bc-warboat-panel.png',
  carving: 'bc-warboat-home.png',
  bust: 'bc-soldierboat-bust.png',
};

export function loadStoneParts({ createImage, baseUrl }) {
  const parts = {};
  for (const [name, file] of Object.entries(PARTS)) {
    const image = createImage();
    image.src = `${baseUrl}assets/sprites/boats/${file}`;
    parts[name] = image;
  }

  return parts;
}
