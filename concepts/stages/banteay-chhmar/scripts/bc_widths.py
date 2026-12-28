"""Paintings whose own pixel size Pixelize guesses wrong, or has to be overruled: the width in game
pixels to use instead. Checked painting by painting on the sheets (notes/pictures.md)."""

GROUPS = {
    # smooth paintings with no grid to find, and skies and strips that must fill their plate
    504: ('baray-far', 'baray-far-r2b', 'cause-far', 'cause-mid', 'yard-far', 'yard-far-r2', 'yard-far-r2b',
          'sky-morning', 'sky-thin', 'sky-pewter', 'sky-sun', 'sky-totality', 'sky-totality-b',
          'fx-horizon', 'fx-stars'),
    # whole screens
    384: ('card', 'card-end', 'card-boss', 'card-boss-r2', 'card-boss-r2b', 'mock-baray', 'mock-baray-r2',
          'mock-baray-r2b', 'mock-causeway', 'mock-gallery', 'mock-heap', 'mock-sanctuary',
          'mock-sanctuary-r2', 'mock-sanctuary-r2b', 'mock-yard'),
    # the carved wall's plates share one scale: a carved soldier stands about 27 w tall
    392: ('wall-army', 'wall-army-b', 'wall-boats', 'wall-daily'),
    168: ('wall-lokesvara', 'wall-lokesvara-b'),
    380: ('cause-rail-r2',),
    342: ('fx-crescents', 'fx-crescents-b', 'stranded-boats-r2'),
    300: ('sanct-skyline', 'sanct-skyline-b'),
    274: ('fx-corona-b',),
    270: ('moat-plane-r2b',),
    228: ('tile-cause-blocks', 'tile-yard-blocks-b', 'warboat-relief-r2'),
    171: ('basin-pillars-r2b',),
}

WIDTHS = {name: width for width, names in GROUPS.items() for name in names}
