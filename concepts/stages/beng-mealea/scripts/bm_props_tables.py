"""What there is to draw: every prop, and the zone or zones it stands in. bm_props_list.py makes the pictures
of them."""
import bm_props_bars as bars
import bm_props_bedding as bedding
import bm_props_candles as candles
import bm_props_carved as carved
import bm_props_courses as courses
import bm_props_covers as covers
import bm_props_falls as falls
import bm_props_ferns as ferns
import bm_props_finials as finials
import bm_props_flowers as flowers
import bm_props_gives as gives
import bm_props_grass as grass
import bm_props_heaps as heaps
import bm_props_hides as hides
import bm_props_jars as jars
import bm_props_lamps as lamps
import bm_props_lintel as lintel
import bm_props_litter as litter
import bm_props_offerings as offerings
import bm_props_pediments as pediments
import bm_props_planks as planks
import bm_props_raiders as raiders
import bm_props_roots as roots
import bm_props_ropes as ropes
import bm_props_sacks as sacks
import bm_props_small as small
import bm_props_tarps as tarps
import bm_props_tools as tools

HIDING = {
    'sledge': (covers.sledge, 'moat'), 'lintel': (lintel.lintel, 'moat'), 'bamboo': (covers.bamboo_stack, 'moat'),
    'planks': (planks.plank_stack, 'field'), 'gable': (pediments.gable_leaning, 'field'), 'cart': (covers.block_cart, 'field'),
    'sacks': (sacks.sacks, 'field'), 'tarp': (tarps.lean_to, 'roof'), 'tarp-bare': (tarps.lean_to_bare, 'roof'),
    'stones': (courses.roof_stones, 'roof'), 'jars': (jars.water_jars, 'roof'), 'fallen-gable': (pediments.gable_fallen, 'pass'),
    'crib': (heaps.crib, 'pass'), 'crates': (hides.tarped_crates, 'pass'), 'pillars': (heaps.pillars, 'heap'),
}

# each thing that only stands about, and the zones it stands in
STANDING = {
    'tool-bag': (tools.tool_bag, 'moat field pass'),
    'coil': (ropes.coil, 'moat field roof'),
    'coil-hung': (ropes.coil_hung, 'field pass'),
    'saw-horse': (tools.saw_horse, 'field'),
    'split-block': (tools.split_block, 'field pass'),
    'crowbars': (tools.crowbars, 'moat pass'),
    'mats': (bedding.mats, 'moat roof pass'),
    'gourd': (bedding.gourd, 'moat field roof'),
    'pot-cold': (raiders.pot_cold, 'pass heap'),
    'carvings': (raiders.carvings, 'moat pass'),
    'spirit-house': (offerings.spirit_house, 'moat'),
    'tray': (offerings.tray, 'moat field'),
    'lotus-pot': (flowers.lotus_pot, 'moat field'),
    'marigolds': (flowers.marigold_bowl, 'moat pass heap'),
    'rice-cakes': (offerings.rice_cakes, 'field'),
    'capital': (carved.capital, 'moat field heap'),
    'baluster': (bars.baluster, 'moat pass'),
    'balusters': (bars.balusters_fallen, 'moat field roof pass'),
    'finial': (finials.finial, 'moat roof'),
    'finial-fallen': (finials.finial_fallen, 'roof heap'),
    'drums': (carved.drums, 'moat field heap'),
    'gable-tip': (pediments.gable_tip, 'field heap'),
    'window': (bars.window, 'roof pass'),
    'pedestal': (carved.pedestal, 'pass heap'),
    'stones-0': (lambda: small.stones(0), 'moat field roof'),
    'stones-1': (lambda: small.stones(1), 'moat field heap'),
    'stones-2': (lambda: small.stones(2, 0.25), 'roof pass heap'),
    'sawdust': (small.sawdust, 'moat field'),
    'mushrooms-0': (lambda: small.mushrooms(0), 'moat field'),
    'mushrooms-1': (lambda: small.mushrooms(1, 'clay'), 'field'),
    'mushrooms-pale': (lambda: small.mushrooms(0, 'lotus'), 'pass'),
}

# what was painted too round to lie on a floor, drawn here for the one ground it lies on
GROUND = {
    'moat-leaves-0': lambda: litter.drift(48, 11, 6, litter.WET), 'moat-leaves-1': lambda: litter.drift(34, 9, 7, litter.WET),
    'field-leaves-0': lambda: litter.drift(50, 11, 2), 'field-leaves-1': lambda: litter.drift(38, 11, 5),
    'roof-leaves-0': lambda: litter.drift(44, 10, 4), 'roof-leaves-1': lambda: litter.drift(34, 9, 3),
    'heap-leaves': lambda: litter.drift(40, 9, 9),
    'moat-fern-0': lambda: ferns.fern('bank'), 'pass-fern-0': lambda: ferns.fern('wall'), 'pass-fern-1': lambda: ferns.fern('seam'),
    'roof-fern': lambda: ferns.fern('dry', 0.1), 'roof-grass-0': lambda: grass.tuft(0), 'moat-grass-0': lambda: grass.tuft(1),
    'moat-grass-1': lambda: grass.tuft(2),
    'field-roots': roots.crawling, 'heap-roots': roots.gripping, 'roof-gable-tip': lambda: pediments.gable_tip(1),
}
MOSSY = {
    'field-moss-0': lambda: litter.moss(0), 'field-moss-1': lambda: litter.moss(1), 'heap-moss': lambda: litter.moss(0),
    'roof-moss': litter.moss_in_joint,
}

# what falls or gives way, by the names the engine's parts are told: it stands on nothing
FALLING = {
    'stone-landed': (falls.step, 'pass'), 'stone-held': (roots.held, 'pass'), 'stone-roots': (roots.roots, 'pass'),
    'stone-loose': (falls.squared, 'pass'), 'stone-corbel': (falls.corbel, 'pass'), 'stone-lotus': (falls.lotus, 'pass'),
    'stone-loose-broken': (falls.squared_broken, 'pass'), 'stone-corbel-broken': (falls.corbel_broken, 'pass'),
    'stone-lotus-broken': (falls.lotus_broken, 'pass'),
    'prop-loaded': (gives.timber_prop, 'pass'), 'prop-fallen': (gives.timber_prop_fallen, 'pass'), 'prop-stone': (gives.prop_stone, 'pass'),
}

FLAMED = {
    'lamp-pole': (lamps.pole_lamp, 'moat field roof pass', [(4, 8)]),
    'lamp-floor': (lamps.floor_lamp, 'field roof pass', [(3, 8)]),
    'lamp-cluster': (lamps.cluster, 'field pass', [(2, 10), (17, 10), (9, 12)]),
    'lamp-hang': (lamps.hanging_lamp, 'field pass', [(2, 31)]),
    'lamp-shelf': (lamps.shelf_lamp, 'field pass', [(4, 10)]),
    'lamp-court': (lamps.court_lamp, 'heap', [(9, 15)]),
}

# what moves: its name, its frames, and the zones it is in
PLAYING = (
    ('candles', candles.candles, 'moat field'),
    ('candles', candles.step_candles, 'pass'),
    ('incense', lambda: [offerings.incense(beat) for beat in range(4)], 'moat field pass'),
    ('gong', lambda: [lamps.gong(swing) for swing in (0, 2, 0, -2)], 'moat pass'),
    ('pot-hot', raiders.pot_hot, 'moat roof'),
    ('krama', lambda: [raiders.krama_line(beat) for beat in range(4)], 'moat roof'),
)
