# the words every Banteay Srei prompt shares, and the list the job files add to (make_batch.py)
RATIOS = {
    'u': '21:9 (Ultrawide)',
    'w': '16:9 (Widescreen)',
    's': '1:1 (Square)',
    'p': '9:16 (Portrait Widescreen)',
}

# Krea's magenta key cuts pink: the stone is always asked for in these words
STONE = 'warm rose-red and coral-terracotta sandstone, the red-orange of fired clay'
# red stone in blue shade mixes to purple unless the shade is named
SHADE = 'its shaded sides dark brick-brown and deep teal'
CARVE = 'carved with leaf scrolls, lotus petals and flame shapes only, no figures and no faces'
LATERITE = 'rust-red pitted laterite'
GREEN = 'dark olive and gold-green leaves and no bright emerald green'

SHADOW = 'cool deep teal-blue shadows on the left sides and undersides'
LIGHT = {
    'moat': 'lit by the first red-gold light of dawn low from the right and by warm orange torchlight, with ' + SHADOW,
    'wall': 'lit by low red-gold dawn sunlight from the right with long ' + SHADOW,
    'burn': 'lit by hot orange firelight from the lower right and a dull red dawn glow from above, with ' + SHADOW,
    'terrace': 'lit by bright warm gold sunrise light from the right with clear ' + SHADOW,
    'court': 'lit by blazing gold-white sunrise light low from the right with a hot gold rim on the right edges and ember-orange firelight from below, with ' + SHADOW,
    'all': 'lit by warm red-gold dawn light from the right with ' + SHADOW,
}
EDGE = {
    'moat': 'red-gold first light from the right',
    'wall': 'low red-gold dawn light from the right',
    'burn': 'hot orange firelight from the lower right',
    'terrace': 'bright gold sunrise light from the right',
}

KEYTAIL = (
    'the shade teal-blue and not black, no ladders, no flags, no banners, no symbols, no people, no text, '
    'no pink, no purple, no black areas, clear readable details, dark outlines'
)
PLATETAIL = (
    'no light rays, no rain, no characters, no birds, no flags, no pink, no purple, no violet, '
    'no black areas, no text'
)
TILE = (
    'pixel art tileset sheet for a side-scrolling platform game, straight side view at eye level, flat with no '
    'perspective, only the front faces are visible and the top surfaces are not visible, '
)
BLOCKS = 'every stone block the same size, square blocks on one regular pixel grid'
BLACK = (
    'on a flat solid pure black #000000 background, evenly spaced, not touching, each one a soft glow drawn in '
    'a few dithered bands that fade into the black'
)

JOBS = []


def job(name, ratio, key, text, **table):
    JOBS.append({'name': name, 'ratio': RATIOS[ratio], 'key': key, 'text': text, 'short': ratio, **table})


def group(title, note=''):
    JOBS.append({'group': title, 'note': note})
