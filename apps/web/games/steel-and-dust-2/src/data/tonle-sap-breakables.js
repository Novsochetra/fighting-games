const SHEET = { sheet: 'tsBreakables', hits: 1 };
const COINS = { loot: ['coin', 'coin', 'coin'] };
const FRUIT = { loot: ['apple', 'coin', 'coin'] };

// what stands in the drowned forest, grey and wet, and what the ship was carrying. The strapped chest and the box with
// the lid are the two that rations come in (a zone's `crateKind`), and never anything else
export const TONLE_SAP_KINDS = {
  forestJar: { ...SHEET, frame: 0, halfWidth: 10, height: 26, ...COINS },
  forestCrate: { ...SHEET, frame: 2, halfWidth: 13, height: 24, ...FRUIT },
  forestBasket: { ...SHEET, frame: 4, halfWidth: 13, height: 23, ...FRUIT },
  forestChest: { ...SHEET, frame: 6, halfWidth: 14, height: 21, ...FRUIT },
  shipTank: { ...SHEET, frame: 8, halfWidth: 9, height: 26, ...COINS },
  shipBox: { ...SHEET, frame: 10, halfWidth: 14, height: 23, ...FRUIT },
  shipCanister: { ...SHEET, frame: 12, halfWidth: 15, height: 20, ...FRUIT },
  shipCase: { ...SHEET, frame: 14, halfWidth: 17, height: 14, ...FRUIT },
};
