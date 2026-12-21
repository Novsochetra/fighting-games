const GAP = 8;

export function formPlace({ box, form, layer }) {
  const below = box.top + box.height + GAP;
  const fits = below + form.height <= layer.height;
  const top = fits ? below : box.top - GAP - form.height;

  return {
    left: Math.max(0, Math.min(box.left, layer.width - form.width)),
    top: Math.max(0, top),
  };
}
