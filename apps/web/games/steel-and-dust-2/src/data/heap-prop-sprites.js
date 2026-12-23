const FENCE = { frameWidth: 42, frameHeight: 43, frames: 3, anchorX: 21, anchorY: 42 };
const THICKET = { frameWidth: 58, frameHeight: 34, frames: 3, anchorX: 29, anchorY: 33 };
// the second has climbed up the end of the ledge over it
const CLIMBED = { ...THICKET, frameWidth: 62, frameHeight: 52, anchorY: 51 };
const SPAN = { frameWidth: 66, frameHeight: 87, frames: 4, anchorX: 33, anchorY: 8 };

// Beng Mealea's thorn fences and old grey spans (LAKE_PROP_SETS). What they do there beyond any other
// road's is written with their pictures:
//   `thorns`: whoever is thrown into the fence is pricked (sim/hazards/thorn-pricks.js),
//   `lands`: over dry ground the span's boards crash down and lie there (sim/hazards/dropped-spans.js),
//     drawn from `frame` of its sheet,
//   `after`: the ticks the next place of a run still holds once the one before it has dropped,
//   `scenes` and `runs`: its sheet in the light of a zone's scene, where that is not the causeway's own, and
//     that of a run of so many spans (render/scene/span-art.js); in the court a fence is a thicket,
//   `next`: the sheet of one with another of its zone before it, so no two there are alike
export const HEAP_PROP_SPRITES = {
  bmThornFence: {
    file: 'bm-fence-moat.png',
    ...FENCE,
    thorns: true,
    scenes: {
      roofs: 'bmThornFenceRoof',
      passages: 'bmThornFencePass',
      sanctuary: 'bmThicket',
    },
  },
  bmThornFenceRoof: { file: 'bm-fence-roof.png', ...FENCE },
  bmThornFencePass: { file: 'bm-fence-passages.png', ...FENCE },
  bmThicket: { file: 'bm-thicket.png', ...THICKET, next: 'bmThicketParted' },
  bmThicketParted: { file: 'bm-thicket-parted.png', ...CLIMBED },
  // the hurdle a Thorn Bearer leaves: the one of his sheet, then snapped, then broken down
  // (bm_raider_left_hurdle.py), as fine as he is and just where he held it as he faces left
  bmHurdle: {
    file: 'bm-hurdle.png',
    frameWidth: 72,
    frameHeight: 76,
    frames: 3,
    anchorX: 29,
    anchorY: 74,
    density: 2,
  },
  bmOldSpan: {
    file: 'bm-planks-moat.png',
    ...SPAN,
    lands: { frame: 3 },
    after: 60,
    scenes: { field: 'bmOldSpanField', roofs: 'bmOldSpanRoof' },
    runs: { 2: 'bmOldSpanRun2' },
  },
  bmOldSpanField: { file: 'bm-planks-field.png', ...SPAN, lands: { frame: 3 } },
  bmOldSpanRoof: { file: 'bm-planks-roof.png', ...SPAN, lands: { frame: 3 } },
  // the Rubble Field's (scripts/bm_scene_field_span.py): eight frames a place (render/scene/bridge-places.js),
  // then its boards on a floor
  bmOldSpanRun2: {
    file: 'bm-planks-field-run.png',
    frameWidth: 66,
    frameHeight: 84,
    frames: 17,
    anchorX: 33,
    anchorY: 30,
    places: 2,
    lands: { frame: 16 },
  },
};
