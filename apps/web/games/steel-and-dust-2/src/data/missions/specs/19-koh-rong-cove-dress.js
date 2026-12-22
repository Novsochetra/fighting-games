export const COVE_DRESS = [
  [48, 'ship-stern', 'behind'],
  [170, 'ship-mast-main', 'behind'],
  // raised so its top is on row 4 over the main deck (+16): what the spar and the pallet hang from
  [166, 'cargo-boom', 150],
  [286, 'ship-mast-fore', 'behind'],
  [208, 'ship-rail', 'behind'],
  [160, 'hide-cargo'],
  [248, 'set-hatch'],
  [128, 'pier-2'],
  [192, 'pier-21'],
  [218, 'pier-14'],
  [276, 'pier-16'],
  [304, 'pier-1'],
  [348, 'ship-quay'],
  [300, 'ship-bow-hull'],
  // ribs over the hull's joints where its decks step down (round 9, row 10)
  ...[99, 233, 263].map((at) => [at, 'ship-rib']),
];
