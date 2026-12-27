// `shiftX`: where a layer's left edge stands on the screen with the camera at the zone's left wall
export const layer = (name, parallax, shiftX, own) => ({
  ...{ name: `baray/${name}`, parallax, shiftX, anchor: 'zone', once: true, fade: true },
  ...own,
});

// one that comes and goes on its own, or stays: neither its zone's end nor its sky takes it along
export const lying = (name, parallax, shiftX, own) =>
  layer(name, parallax, shiftX, { fade: false, uncut: true, ...own });
