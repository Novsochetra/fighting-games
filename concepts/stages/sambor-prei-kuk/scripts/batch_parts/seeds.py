# every name that has ever been given a seed, in the order the seeds were given: a job's seed is
# 21001 plus its place here, so taking a job out of the batch or putting one in never moves another
# job's seed. A name that is no longer in the batch stays, so its seed is never used again; a new job
# is added at the end. `sp-dig-plank-walks` keeps the seed it had as `sp-tile-dig-ledges`.
ROUND_ONE = [
    'sp-sky-forest', 'sp-sky-moat', 'sp-sky-noon', 'sp-sky-noon-b', 'sp-card', 'sp-card-boss', 'sp-forest-far',
    'sp-forest-mid', 'sp-forest-near', 'sp-forest-front', 'sp-forest-canopy', 'sp-tile-forest-top',
    'sp-tile-forest-top-b', 'sp-tile-forest-caps', 'sp-tile-earth-fill', 'sp-tile-forest-under',
    'sp-tile-forest-steps', 'sp-tile-forest-ledges', 'sp-tile-forest-face', 'sp-tile-forest-dress',
    'sp-tree-fall', 'sp-raft-landings', 'sp-raft', 'sp-raft-b', 'sp-moat-water', 'sp-moat-surface', 'sp-canoe',
    'sp-ride-passing', 'sp-moat-far', 'sp-moat-mid', 'sp-tower-octagon', 'sp-tower-octagon-b', 'sp-wall-palace',
    'sp-wall-palace-b', 'sp-moat-near', 'sp-moat-front', 'sp-tile-moat-top', 'sp-tile-moat-top-b',
    'sp-tile-moat-caps', 'sp-tile-laterite-fill', 'sp-tile-moat-under', 'sp-tile-moat-steps',
    'sp-tile-moat-ledges', 'sp-tile-moat-face', 'sp-tile-moat-piers', 'sp-tile-moat-dress',
    'sp-tower-topple-moat', 'sp-palisade-break', 'sp-boardwalk', 'sp-ravine-far', 'sp-ravine-back',
    'sp-ravine-near', 'sp-ravine-front', 'sp-tile-ravine-top', 'sp-tile-ravine-bed', 'sp-tile-ravine-caps',
    'sp-tile-ravine-fill', 'sp-tile-ravine-under', 'sp-tile-ravine-steps', 'sp-tile-ravine-ledges',
    'sp-tile-ravine-face', 'sp-tile-ravine-dress', 'sp-tower-topple', 'sp-tower-topple-b', 'sp-tower-bridge',
    'sp-tower-bridge-b', 'sp-tower-shores', 'sp-bridge-rope', 'sp-fig-far', 'sp-fig-mid', 'sp-tower-fig',
    'sp-tower-fig-b', 'sp-fig-near', 'sp-fig-front', 'sp-fig-hang', 'sp-tile-fig-top', 'sp-tile-fig-top-b',
    'sp-tile-fig-caps', 'sp-tile-brick-fill', 'sp-tile-fig-under', 'sp-tile-fig-steps', 'sp-tile-fig-ledges',
    'sp-tile-fig-face', 'sp-tile-fig-roots', 'sp-tile-fig-dress', 'sp-pier-topple', 'sp-floor-break',
    'sp-slab-crack', 'sp-root-burst', 'sp-scaffold', 'sp-dig-back', 'sp-dig-near', 'sp-dig-front',
    'sp-tile-dig-top', 'sp-tile-dig-caps', 'sp-tile-dig-ceiling', 'sp-tile-dig-steps', 'sp-dig-plank-walks',
    'sp-tile-dig-face', 'sp-tile-dig-dress', 'sp-dig-props', 'sp-shaft-dig', 'sp-shaft-dig-b', 'sp-hoist',
    'sp-hoist-b', 'sp-tile-hoist-frame', 'sp-hoist-gear', 'sp-sanctuary', 'sp-sanctuary-b', 'sp-terrace-mid',
    'sp-terrace-props', 'sp-terrace-front', 'sp-tile-terrace-top', 'sp-tile-terrace-caps',
    'sp-tile-terrace-dress', 'sp-platforms', 'sp-lamps', 'sp-dress-raiders', 'sp-dress-offerings',
    'sp-dress-carvings', 'sp-breakables-crates', 'sp-breakables-jars', 'sp-breakables-camp',
    'sp-barricade-break', 'sp-hide-cart', 'sp-hide-cart-b', 'sp-hide-forest', 'sp-hide-moat', 'sp-hide-ravine',
    'sp-hide-fig', 'sp-hide-dig', 'sp-fx-debris', 'sp-fx-bricks', 'sp-fx-boss', 'sp-fx-leaves',
    'sp-fx-dust-low', 'sp-fx-dust-low-b', 'sp-fx-dust-shafts', 'sp-fx-dust-shafts-b', 'sp-fx-dust-burst',
    'sp-fx-dust-puffs', 'sp-fx-dapple', 'sp-fx-motes', 'sp-fx-light', 'sp-fx-flame', 'sp-fx-water',
    'sp-fx-boss-light', 'sp-life-doves', 'sp-life-birds', 'sp-life-small', 'sp-life-bees', 'sp-life-oxen',
    'sp-loot', 'sp-door-end', 'sp-door-end-b', 'sp-door-end-tall', 'sp-hodman', 'sp-shorer', 'sp-hauler',
    'sp-boss-roar', 'sp-boss-roar-b', 'sp-boss-watch', 'sp-boss-pounce', 'sp-boss-stone', 'sp-mock-forest',
    'sp-mock-moat', 'sp-mock-ravine', 'sp-mock-fig', 'sp-mock-dig', 'sp-mock-terrace',
]
BLOCK_SHEETS = [
    'sp-tile-forest-blocks', 'sp-tile-forest-blocks-b', 'sp-tile-moat-blocks', 'sp-tile-moat-blocks-b',
    'sp-tile-ravine-blocks', 'sp-tile-ravine-blocks-b', 'sp-tile-fig-blocks', 'sp-tile-fig-blocks-b',
    'sp-tile-dig-blocks', 'sp-tile-dig-blocks-b', 'sp-tile-terrace-blocks', 'sp-tile-terrace-blocks-b',
]
SEEDED = ROUND_ONE + BLOCK_SHEETS
