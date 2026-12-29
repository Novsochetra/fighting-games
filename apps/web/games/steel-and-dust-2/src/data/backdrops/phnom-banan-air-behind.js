// hangs what a zone's air moves behind its far layers on the layers it names, after whatever a
// layer has behind it already; a layer is found by its name
export const behindLayers = (layers, behind = {}) =>
  layers.map((layer) =>
    behind[layer.name]
      ? { ...layer, airBehind: [...(layer.airBehind ?? []), ...behind[layer.name]] }
      : layer,
  );
